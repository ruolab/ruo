import SwiftUI

/// A recently opened dev server, kept across launches.
struct RecentProject: Codable, Identifiable {
    var address: String
    var openedAt: Date
    var id: String { address }
}

struct ContentView: View {
    @AppStorage("ruo.address") private var address = "ruo://127.0.0.1:8000"
    @AppStorage("ruo.recent") private var recentData = "[]"
    @AppStorage("ruo.appearance") private var appearance = Appearance.system.rawValue
    @State private var target: URL?

    /// The address passed by `xtool launch dev.ruo.go ruo-url=<address>`.
    private var launchAddress: String? {
        let prefix = "ruo-url="
        guard let argument = ProcessInfo.processInfo.arguments.first(where: { $0.hasPrefix(prefix) })
        else { return nil }
        return String(argument.dropFirst(prefix.count))
    }

    var body: some View {
        TabView {
            HomeView(recent: recent, open: open, remove: remove, clearRecent: clearRecent)
                .tabItem { Label("Home", systemImage: "house.fill") }
            LearnView()
                .tabItem { Label("Learn", systemImage: "book.fill") }
            DiagnosticsView(address: address, recentCount: recent.count)
                .tabItem { Label("Diagnostics", systemImage: "stethoscope") }
            SettingsView(appearance: appearanceBinding, clearRecent: clearRecent)
                .tabItem { Label("Settings", systemImage: "gearshape") }
        }
        .tint(Design.blue)
        .preferredColorScheme(Appearance(rawValue: appearance)?.colorScheme)
        .fullScreenCover(isPresented: presented) {
            if let target {
                DestinationView(url: target) { self.target = nil }
            }
        }
        .onAppear {
            migratePairingAddresses()
            if let launchAddress {
                open(launchAddress)
            }
        }
        // Scanning the terminal QR opens Ruo Go on the ruo:// address.
        .onOpenURL { url in open(url.absoluteString) }
    }

    private var appearanceBinding: Binding<Appearance> {
        Binding(
            get: { Appearance(rawValue: appearance) ?? .system },
            set: { appearance = $0.rawValue }
        )
    }

    private var presented: Binding<Bool> {
        Binding(
            get: { target != nil },
            set: { shown in
                if !shown { target = nil }
            }
        )
    }

    private var recent: [RecentProject] {
        // Stale entries from an older build would be dead rows.
        decodedRecent().filter { ruoWebURL(from: $0.address) != nil }
    }

    private func decodedRecent() -> [RecentProject] {
        guard let data = recentData.data(using: .utf8) else { return [] }
        return (try? JSONDecoder().decode([RecentProject].self, from: data)) ?? []
    }

    private func open(_ address: String) {
        let text = address.trimmingCharacters(in: .whitespacesAndNewlines)
        guard let url = ruoWebURL(from: text) else { return }
        // The pairing token is one-time: this load redeems it, but keeping it
        // would make the entry fail with a 401 on reopen.
        let durable = withoutToken(text)
        self.address = durable
        target = url
        remember(durable)
    }

    /// Older builds stored the one-time pairing URL in the address and the
    /// recent list; strip the spent token so those entries work again.
    private func migratePairingAddresses() {
        address = withoutToken(address)
        let projects = decodedRecent()
        var seen = Set<String>()
        let cleaned = projects
            .map { RecentProject(address: withoutToken($0.address), openedAt: $0.openedAt) }
            .filter { seen.insert($0.address).inserted }
        if cleaned.map(\.address) != projects.map(\.address) {
            save(Array(cleaned.prefix(8)))
        }
    }

    /// *text* without its one-time pairing token: the durable address.
    private func withoutToken(_ text: String) -> String {
        guard var components = URLComponents(string: text) else { return text }
        let items = components.queryItems?.filter { $0.name != "token" }
        components.queryItems = (items?.isEmpty ?? true) ? nil : items
        return components.string ?? text
    }

    private func remember(_ address: String) {
        var projects = recent.filter { $0.address != address }
        projects.insert(RecentProject(address: address, openedAt: Date()), at: 0)
        save(Array(projects.prefix(8)))
    }

    private func remove(_ project: RecentProject) {
        save(recent.filter { $0.address != project.address })
    }

    private func clearRecent() {
        recentData = "[]"
    }

    private func save(_ projects: [RecentProject]) {
        guard let data = try? JSONEncoder().encode(projects),
            let text = String(data: data, encoding: .utf8)
        else { return }
        recentData = text
    }
}
