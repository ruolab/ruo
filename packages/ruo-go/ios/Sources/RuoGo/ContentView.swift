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
    @State private var target: URL?

    /// The address passed by `xtool launch dev.ruo.go ruo-url=<address>`.
    private var launchAddress: String? {
        let prefix = "ruo-url="
        guard let argument = ProcessInfo.processInfo.arguments.first(where: { $0.hasPrefix(prefix) })
        else { return nil }
        return String(argument.dropFirst(prefix.count))
    }

    var body: some View {
        HomeView(
            address: $address,
            recent: recent,
            open: open,
            remove: remove
        )
        .fullScreenCover(isPresented: presented) {
            if let target {
                DestinationView(url: target) { self.target = nil }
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

    private var presented: Binding<Bool> {
        Binding(
            get: { target != nil },
            set: { shown in
                if !shown { target = nil }
            }
        )
    }

    private var recent: [RecentProject] {
        guard let data = recentData.data(using: .utf8) else { return [] }
        let projects = (try? JSONDecoder().decode([RecentProject].self, from: data)) ?? []
        // Stale entries from an older build would be dead rows.
        return projects.filter { ruoWebURL(from: $0.address) != nil }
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
