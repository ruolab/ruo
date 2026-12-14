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

/// The Ruo app running in the dev server, shown in a web view.
struct RuoWebView: UIViewRepresentable {
    let url: URL
    let reloadToken: Int
    @Binding var loading: Bool
    @Binding var error: String?

    func makeUIView(context: Context) -> WKWebView {
        let configuration = WKWebViewConfiguration()
        configuration.allowsInlineMediaPlayback = true
        let view = WKWebView(frame: .zero, configuration: configuration)
        view.navigationDelegate = context.coordinator
        view.allowsBackForwardNavigationGestures = true
        context.coordinator.loaded = url
        view.load(URLRequest(url: url))
        return view
    }

    func updateUIView(_ view: WKWebView, context: Context) {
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

/// The opened project, full screen, with Go chrome kept out of the way.
struct DestinationView: View {
    let url: URL
    let close: () -> Void
    @State private var error: String?
    @State private var loading = true
    @State private var reloadToken = 0

    var body: some View {
        ZStack(alignment: .topTrailing) {
            RuoWebView(url: url, reloadToken: reloadToken, loading: $loading, error: $error)
                .ignoresSafeArea()

            if error == nil {
                controls
                    .transition(.opacity)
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
        .animation(.snappy, value: error)
        .animation(.snappy, value: loading)
    }

    private var controls: some View {
        HStack(spacing: 0) {
            Button(action: close) {
                Image(systemName: "house.fill")
                    .frame(width: 44, height: 34)
                    .contentShape(Rectangle())
            }
            .accessibilityLabel("Home")

            Divider()
                .frame(height: 16)

            Button {
                reloadToken += 1
                Haptics.tap()
            } label: {
                Image(systemName: "arrow.clockwise")
                    .frame(width: 44, height: 34)
                    .contentShape(Rectangle())
            }
            .accessibilityLabel("Reload")

            Divider()
                .frame(height: 16)

            Menu {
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
            } label: {
                Image(systemName: "ellipsis")
                    .frame(width: 44, height: 34)
                    .contentShape(Rectangle())
            }
            .accessibilityLabel("More")
        }
        .font(.footnote.weight(.semibold))
        .foregroundStyle(.primary)
        .padding(5)
        .background(.thinMaterial, in: Capsule())
        .overlay(
            Capsule()
                .strokeBorder(Color(uiColor: .separator), lineWidth: 0.5)
        )
        .shadow(color: .black.opacity(0.12), radius: 10, y: 4)
        .padding(10)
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
