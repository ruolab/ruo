import SwiftUI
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
    @Binding var error: String?

    func makeUIView(context: Context) -> WKWebView {
        let view = WKWebView()
        view.navigationDelegate = context.coordinator
        view.load(URLRequest(url: url))
        return view
    }

    func updateUIView(_ view: WKWebView, context: Context) {
        if context.coordinator.lastReload != reloadToken {
            context.coordinator.lastReload = reloadToken
            view.reload()
        } else if view.url != url {
            view.load(URLRequest(url: url))
        }
    }

    func makeCoordinator() -> Coordinator {
        Coordinator(error: $error)
    }

    final class Coordinator: NSObject, WKNavigationDelegate {
        var lastReload = 0
        @Binding var error: String?

        init(error: Binding<String?>) {
            _error = error
        }

        func webView(_ view: WKWebView, didFinish navigation: WKNavigation!) {
            error = nil
        }

        func webView(
            _ view: WKWebView,
            didFailProvisionalNavigation navigation: WKNavigation!,
            withError failure: Error
        ) {
            let code = (failure as NSError).code
            error = code == NSURLErrorCannotConnectToHost
                || code == NSURLErrorTimedOut
                || code == NSURLErrorCannotFindHost
                ? "Cannot reach the Ruo server. Same Wi-Fi? Is ruo start running, and the port right? Local network permission allowed for Ruo Go?"
                : failure.localizedDescription
        }
    }
}

struct ContentView: View {
    @AppStorage("ruo.address") private var address = "ruo://127.0.0.1:8000"
    @State private var target: URL?
    @State private var reloadToken = 0
    @State private var error: String?

    /// The address passed by `xtool launch dev.ruo.go ruo-url=<address>`.
    private var launchAddress: String? {
        let prefix = "ruo-url="
        guard let argument = ProcessInfo.processInfo.arguments.first(where: { $0.hasPrefix(prefix) })
        else { return nil }
        return String(argument.dropFirst(prefix.count))
    }

    var body: some View {
        VStack(spacing: 8) {
            HStack(spacing: 8) {
                TextField("ruo://machine:port", text: $address)
                    .textFieldStyle(.roundedBorder)
                    .autocorrectionDisabled()
                    .textInputAutocapitalization(.never)
                    .keyboardType(.URL)
                Button("Connect") {
                    target = ruoWebURL(from: address)
                }
                .buttonStyle(.borderedProminent)
                if target != nil {
                    Button {
                        reloadToken += 1
                    } label: {
                        Image(systemName: "arrow.clockwise")
                    }
                    .buttonStyle(.bordered)
                }
            }
            .padding(.horizontal)
            if let error {
                Text(error)
                    .font(.footnote)
                    .foregroundStyle(.red)
                    .multilineTextAlignment(.center)
                    .padding(.horizontal)
            }
            if let target {
                RuoWebView(url: target, reloadToken: reloadToken, error: $error)
            } else {
                Text("Enter the ruo:// address printed by `ruo start`.")
                    .font(.footnote)
                    .foregroundStyle(.secondary)
                Spacer()
            }
        }
        .padding(.top)
        .onAppear {
            if let launchAddress {
                address = launchAddress
                target = ruoWebURL(from: launchAddress)
            } else if target == nil {
                target = ruoWebURL(from: address)
            }
        }
        // Scanning the terminal QR opens Ruo Go on the ruo:// address.
        .onOpenURL { url in
            address = url.absoluteString
            target = ruoWebURL(from: address)
        }
    }
}
