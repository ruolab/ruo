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
struct DestinationView: View {
    let url: URL
    let close: () -> Void
    @State private var error: String?
    @State private var loading = true
    @State private var reloadToken = 0
    @State private var showMenu = false
    @Environment(\.accessibilityVoiceOverEnabled) private var voiceOver
    @Environment(\.accessibilitySwitchControlEnabled) private var switchControl

    var body: some View {
        ZStack(alignment: .topTrailing) {
            RuoWebView(
                url: url,
                reloadToken: reloadToken,
                onShake: { showMenu = true },
                loading: $loading,
                error: $error
            )
            .ignoresSafeArea()

            if voiceOver || switchControl {
                menuButton
            }

            if let error {
                errorState(error)
                    .transition(.opacity)
            }
        }
        .overlay(alignment: .top) {
            if loading, error == nil {
                ProgressView()
                    .progressViewStyle(.linear)
                    .tint(RuoTheme.brand)
                    .ignoresSafeArea(edges: .top)
                    .transition(.opacity)
            }
        }
        .sheet(isPresented: $showMenu) { devMenu }
        .animation(.snappy, value: error)
        .animation(.snappy, value: loading)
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
            .tint(RuoTheme.brand)
            Button("Home", action: close)
                .buttonStyle(.bordered)
        }
        .frame(maxWidth: .infinity, maxHeight: .infinity)
        .background(Color(uiColor: .systemBackground))
    }
}
