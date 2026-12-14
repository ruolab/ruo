import SwiftUI
import UIKit
import WebKit

/// `ruo://machine:port` (or an http URL) as the address the web view loads.
func ruoWebURL(from address: String) -> URL? {
    let text = address.trimmingCharacters(in: .whitespacesAndNewlines)
    guard !text.isEmpty, var components = URLComponents(string: text) else { return nil }
    if components.scheme == "ruo" {
        components.scheme = "http"
    }
    guard components.scheme == "http" || components.scheme == "https", components.host != nil else {
        return nil
    }
    if components.path.isEmpty {
        components.path = "/"
    }
    return components.url
}

/// The web view plus the shake that opens the dev menu.
final class WebContainer: UIView {
    let webView: WKWebView
    var onShake: (() -> Void)?

    init(webView: WKWebView) {
        self.webView = webView
        super.init(frame: .zero)
        webView.autoresizingMask = [.flexibleWidth, .flexibleHeight]
        webView.frame = bounds
        addSubview(webView)
    }

    required init?(coder: NSCoder) {
        fatalError("not used")
    }

    // A shake travels up the responder chain from the web view to here.
    override func motionEnded(_ motion: UIEvent.EventSubtype, with event: UIEvent?) {
        if motion == .motionShake {
            onShake?()
        }
        super.motionEnded(motion, with: event)
    }
}

/// *address* without its one-time pairing token: the durable address.
func ruoDurableAddress(_ address: String) -> String {
    guard var components = URLComponents(string: address) else { return address }
    let items = components.queryItems?.filter { $0.name != "token" }
    components.queryItems = (items?.isEmpty ?? true) ? nil : items
    return components.string ?? address
}

/// The Ruo app running in the dev server, shown in a web view.
struct RuoWebView: UIViewRepresentable {
    let url: URL
    let reloadToken: Int
    let onShake: () -> Void
    @Binding var loading: Bool
    @Binding var error: String?

    func makeUIView(context: Context) -> WebContainer {
        let configuration = WKWebViewConfiguration()
        configuration.allowsInlineMediaPlayback = true
        let webView = WKWebView(frame: .zero, configuration: configuration)
        webView.navigationDelegate = context.coordinator
        webView.allowsBackForwardNavigationGestures = true
        context.coordinator.loaded = url
        webView.load(URLRequest(url: url))
        let container = WebContainer(webView: webView)
        container.onShake = onShake
        return container
    }

    func updateUIView(_ container: WebContainer, context: Context) {
        container.onShake = onShake
        let view = container.webView
        let coordinator = context.coordinator
        if coordinator.lastReload != reloadToken {
            coordinator.lastReload = reloadToken
            // After a pairing redirect the view is on "/": reload that page,
            // not the one-time /go URL. A failed first load has no page yet.
            if view.url == nil {
                view.load(URLRequest(url: url))
            } else {
                view.reload()
            }
        } else if coordinator.loaded != url {
            // Only a real address change loads again: a state update must not
            // replay the one-time pairing URL.
            coordinator.loaded = url
            view.load(URLRequest(url: url))
        }
    }

    func makeCoordinator() -> Coordinator {
        Coordinator(loading: $loading, error: $error)
    }

    final class Coordinator: NSObject, WKNavigationDelegate {
        var lastReload = 0
        var loaded: URL?
        @Binding var loading: Bool
        @Binding var error: String?

        init(loading: Binding<Bool>, error: Binding<String?>) {
            _loading = loading
            _error = error
        }

        func webView(_ view: WKWebView, didStartProvisionalNavigation navigation: WKNavigation!) {
            loading = true
            error = nil
        }

        func webView(_ view: WKWebView, didFinish navigation: WKNavigation!) {
            loading = false
            error = nil
        }

        func webView(_ view: WKWebView, didFail navigation: WKNavigation!, withError failure: Error) {
            loading = false
            error = message(for: failure)
        }

        func webView(
            _ view: WKWebView,
            didFailProvisionalNavigation navigation: WKNavigation!,
            withError failure: Error
        ) {
            loading = false
            error = message(for: failure)
        }

        func webView(
            _ view: WKWebView,
            decidePolicyFor navigationAction: WKNavigationAction
        ) async -> WKNavigationActionPolicy {
            if let url = navigationAction.request.url,
                let scheme = url.scheme?.lowercased(),
                ["mailto", "tel", "sms"].contains(scheme)
            {
                // Hand the system what the web view cannot show.
                await UIApplication.shared.open(url)
                return .cancel
            }
            // Links that ask for a new window (target=_blank) load in place:
            // there is no second web view to show them.
            if navigationAction.targetFrame == nil, let url = navigationAction.request.url {
                view.load(URLRequest(url: url))
                return .cancel
            }
            return .allow
        }

        func webViewWebContentProcessDidTerminate(_ webView: WKWebView) {
            webView.reload()
        }

        func webView(
            _ webView: WKWebView,
            decidePolicyFor navigationResponse: WKNavigationResponse
        ) async -> WKNavigationResponsePolicy {
            // An expired pairing token gets a 401 from /go. The app itself
            // is public, so open its address.
            if let response = navigationResponse.response as? HTTPURLResponse,
                response.statusCode == 401,
                let address = response.url?.absoluteString
            {
                let durable = ruoDurableAddress(address)
                if durable != address, let url = URL(string: durable) {
                    webView.load(URLRequest(url: url))
                    return .cancel
                }
            }
            return .allow
        }

        private func message(for failure: Error) -> String {
            let code = (failure as NSError).code
            return code == NSURLErrorCannotConnectToHost
                || code == NSURLErrorTimedOut
                || code == NSURLErrorCannotFindHost
                ? "Same Wi-Fi? Is ruo start running, and the port right? Local network permission allowed for Ruo Go?"
                : failure.localizedDescription
        }
    }
}

/// The opened project, full screen: the app alone, no browser chrome.
///
/// A shake opens the dev menu; with VoiceOver or Switch Control on, a small
/// menu button does the same, since a shake is not reachable there.
struct DestinationView: View {    let url: URL
    let close: () -> Void
    @State private var error: String?
    @State private var loading = true
    @State private var reloadToken = 0
    @State private var showMenu = false
    @State private var nativeFailure: NativeFailure?
    @State private var nativeDone = false
    @AppStorage("ruo.shake") private var shakeMenu = true
    @Environment(\.accessibilityVoiceOverEnabled) private var voiceOver
    @Environment(\.accessibilitySwitchControlEnabled) private var switchControl

    var body: some View {
        ZStack(alignment: .topTrailing) {
            if nativeDone {
                RuoWebView(
                    url: url,
                    reloadToken: reloadToken,
                    onShake: {
                        if shakeMenu { showMenu = true }
                    },
                    loading: $loading,
                    error: $error
                )
                .ignoresSafeArea()
                .transition(.opacity)
            } else {
                startingView
            }

            if voiceOver || switchControl {
                menuButton
            }

            if let error {
                errorState(error)
                    .transition(.opacity)
            }
        }
        .overlay(alignment: .top) {
            if nativeDone, loading, error == nil {
                ProgressView()
                    .progressViewStyle(.linear)
                    .tint(Design.blue)
                    .ignoresSafeArea(edges: .top)
                    .transition(.opacity)
            }
        }
        .task(id: url) { await startNativeRuntime() }
        .sheet(isPresented: $showMenu) { devMenu }
        .sheet(item: $nativeFailure) { failure in
            NativeErrorSheet(
                message: failure.message,
                retry: {
                    nativeFailure = nil
                    nativeDone = false
                    Task { await startNativeRuntime() }
                },
                done: { nativeFailure = nil }
            )
        }
        .animation(.snappy, value: error)
        .animation(.snappy, value: loading)
    }

    /// Syncs the project sources and runs them with the embedded Python.
    /// The web view only appears when the native runtime cannot start; the
    /// reason is then shown and sent to the dev server's log.
    private func startNativeRuntime() async {
        let documents = FileManager.default.urls(for: .documentDirectory, in: .userDomainMask)[0]
        let flag = documents.appendingPathComponent("ruo-native.running")
        var failure: String?
        if FileManager.default.fileExists(atPath: flag.path) {
            try? FileManager.default.removeItem(at: flag)
            failure = "The native runtime crashed last time: showing the web view."
        } else if let source = URL(string: "/source.zip", relativeTo: url),
            let (data, response) = try? await URLSession.shared.data(from: source),
            (response as? HTTPURLResponse)?.statusCode == 200,
            (try? data.write(to: documents.appendingPathComponent("ruo-source.zip"))) != nil
        {
            FileManager.default.createFile(atPath: flag.path, contents: nil)
            failure = PythonRuntime.runProject(
                zip: documents.appendingPathComponent("ruo-source.zip"),
                into: documents.appendingPathComponent("ruo-project"),
                server: source,
                // Hot reload starts from this version: no second download.
                tag: (response as? HTTPURLResponse)?.value(forHTTPHeaderField: "ETag") ?? "",
                logEndpoint: URL(string: "/native-log", relativeTo: url) ?? url
            )
            try? FileManager.default.removeItem(at: flag)
        } else {
            failure = "Source sync unavailable: is ruo start running?"
        }
        if let failure {
            report("Native runtime failed for \(url.absoluteString):\n\(failure)")
            withAnimation(.snappy) { nativeDone = true }
            nativeFailure = NativeFailure(message: failure)
        } else {
            report("Native runtime started for \(url.absoluteString)")
            close()
        }
    }

    /// Sends a line to the dev server, which logs it in the project.
    private func report(_ text: String) {
        guard let endpoint = URL(string: "/native-log", relativeTo: url) else { return }
        var request = URLRequest(url: endpoint)
        request.httpMethod = "POST"
        request.httpBody = Data(text.utf8)
        URLSession.shared.dataTask(with: request).resume()
    }

    private var startingView: some View {
        VStack(spacing: 12) {
            ProgressView()
            Text("Starting the native runtime…")
                .font(.subheadline)
                .foregroundStyle(.secondary)
        }
        .frame(maxWidth: .infinity, maxHeight: .infinity)
        .background(Color.systemBackground.ignoresSafeArea())
    }

    private var menuButton: some View {
        Button {
            showMenu = true
        } label: {
            Image(systemName: "ellipsis")
                .font(.footnote.weight(.semibold))
                .frame(width: 44, height: 34)
                .background(.thinMaterial, in: Capsule())
        }
        .padding(10)
        .accessibilityLabel("Dev Menu")
    }

    private var devMenu: some View {
        NavigationStack {
            List {
                Section {
                    Button {
                        showMenu = false
                        reloadToken += 1
                    } label: {
                        Label("Reload", systemImage: "arrow.clockwise")
                    }
                    Button {
                        UIPasteboard.general.string = url.absoluteString
                        Haptics.tap()
                    } label: {
                        Label("Copy Address", systemImage: "doc.on.doc")
                    }
                    Button {
                        UIApplication.shared.open(url)
                    } label: {
                        Label("Open in Browser", systemImage: "safari")
                    }
                }
                Section {
                    Button {
                        showMenu = false
                        close()
                    } label: {
                        Label("Go Home", systemImage: "house")
                    }
                }
            }
            .navigationTitle("Dev Menu")
            .navigationBarTitleDisplayMode(.inline)
            .toolbar {
                ToolbarItem(placement: .confirmationAction) {
                    Button("Done") { showMenu = false }
                }
            }
        }
        .presentationDetents([.medium])
        .presentationDragIndicator(.visible)
    }

    private func errorState(_ message: String) -> some View {
        ContentUnavailableView {
            Label("Can't reach the server", systemImage: "wifi.exclamationmark")
        } description: {
            Text(message)
        } actions: {
            Button("Try Again") {
                reloadToken += 1
                Haptics.tap()
            }
            .buttonStyle(.borderedProminent)
            .tint(Design.blue)
            Button("Home", action: close)
                .buttonStyle(.bordered)
        }
        .frame(maxWidth: .infinity, maxHeight: .infinity)
        .background(Color(uiColor: .systemBackground))
    }
}

/// A failed native runtime start, with its full traceback.
struct NativeFailure: Identifiable {
    let id = UUID()
    let message: String
}

/// The React Native-style error sheet: the traceback, retry or dismiss.
struct NativeErrorSheet: View {
    let message: String
    let retry: () -> Void
    let done: () -> Void

    var body: some View {
        NavigationStack {
            ScrollView {
                Text(message)
                    .font(.system(.caption, design: .monospaced))
                    .textSelection(.enabled)
                    .frame(maxWidth: .infinity, alignment: .leading)
                    .padding()
            }
            .navigationTitle("Native Runtime Error")
            .navigationBarTitleDisplayMode(.inline)
            .toolbar {
                ToolbarItem(placement: .confirmationAction) {
                    Button("Done", action: done)
                }
            }
            .safeAreaInset(edge: .bottom) {
                HStack(spacing: 10) {
                    Button("Try Again", action: retry)
                        .buttonStyle(.borderedProminent)
                        .tint(Design.blue)
                    Button("Copy") {
                        UIPasteboard.general.string = message
                    }
                    .buttonStyle(.bordered)
                }
                .padding()
                .background(.bar)
            }
        }
        .presentationDetents([.medium, .large])
    }
}
