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
        Coordinator(error: $error)
    }

    final class Coordinator: NSObject, WKNavigationDelegate {
        var lastReload = 0
        var loaded: URL?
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

/// A recently opened dev server, kept across launches.
struct RecentProject: Codable, Identifiable {
    var address: String
    var openedAt: Date
    var id: String { address }
}

struct ContentView: View {
    @AppStorage("ruo.address") private var address = "ruo://127.0.0.1:8000"
    @AppStorage("ruo.recent") private var recentData = "[]"
    @State private var target: URL?

    /// The address passed by `xtool launch dev.ruo.go ruo-url=<address>`.
    private var launchAddress: String? {
        let prefix = "ruo-url="
        guard let argument = ProcessInfo.processInfo.arguments.first(where: { $0.hasPrefix(prefix) })
        else { return nil }
        return String(argument.dropFirst(prefix.count))
    }

    var body: some View {
        Group {
            if let target {
                DestinationView(url: target) { self.target = nil }
            } else {
                HomeView(
                    address: $address,
                    recent: recent,
                    open: open,
                    remove: remove
                )
            }
        }
        .onAppear {
            if let launchAddress {
                open(launchAddress)
            }
        }
        // Scanning the terminal QR opens Ruo Go on the ruo:// address.
        .onOpenURL { url in open(url.absoluteString) }
    }

    private var recent: [RecentProject] {
        guard let data = recentData.data(using: .utf8) else { return [] }
        return (try? JSONDecoder().decode([RecentProject].self, from: data)) ?? []
    }

    private func open(_ address: String) {
        let text = address.trimmingCharacters(in: .whitespacesAndNewlines)
        guard let url = ruoWebURL(from: text) else { return }
        self.address = text
        target = url
        remember(text)
    }

    private func remember(_ address: String) {
        var projects = recent.filter { $0.address != address }
        projects.insert(RecentProject(address: address, openedAt: Date()), at: 0)
        save(Array(projects.prefix(8)))
    }

    private func remove(_ project: RecentProject) {
        save(recent.filter { $0.address != project.address })
    }

    private func save(_ projects: [RecentProject]) {
        guard let data = try? JSONEncoder().encode(projects),
            let text = String(data: data, encoding: .utf8)
        else { return }
        recentData = text
    }
}
