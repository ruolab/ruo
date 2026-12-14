import SwiftUI
import UIKit

/// The icon of a Ruo project, read from its web app: the manifest icons
/// (raster ones) or the usual favicon files. Falls back to the terminal tile
/// when the server has none - an SVG favicon cannot be shown by UIKit.
struct ProjectIcon: View {
    let address: String
    var size: CGFloat = 30

    @State private var image: UIImage?

    var body: some View {
        Group {
            if let image {
                Image(uiImage: image)
                    .resizable()
                    .scaledToFill()
            } else {
                Image(systemName: "terminal")
                    .font(.system(size: size * 0.47, weight: .semibold))
                    .foregroundStyle(.secondary)
                    .frame(maxWidth: .infinity, maxHeight: .infinity)
                    .background(Color(uiColor: .tertiarySystemFill))
            }
        }
        .frame(width: size, height: size)
        .clipShape(RoundedRectangle(cornerRadius: 7, style: .continuous))
        .accessibilityHidden(true)
        .task(id: address) {
            guard image == nil,
                let data = await ProjectIcons.shared.iconData(for: address),
                let loaded = UIImage(data: data)
            else { return }
            image = loaded
        }
    }
}

/// Fetches and caches project icons, so scrolling does not refetch them.
actor ProjectIcons {
    static let shared = ProjectIcons()

    private struct Manifest: Decodable {
        struct Icon: Decodable {
            let src: String
            let type: String?
        }

        let icons: [Icon]?
    }

    private var cache: [String: Data?] = [:]

    func iconData(for address: String) async -> Data? {
        if let cached = cache[address] {
            return cached
        }
        let data = await fetch(address)
        cache[address] = data
        return data
    }

    private func fetch(_ address: String) async -> Data? {
        guard let base = ruoWebURL(from: address) else { return nil }
        var candidates = await manifestIcons(base)
        candidates += ["apple-touch-icon.png", "favicon.png", "favicon.ico"].compactMap {
            URL(string: $0, relativeTo: base)
        }
        for url in candidates {
            var request = URLRequest(url: url)
            request.timeoutInterval = 3
            guard let (data, response) = try? await URLSession.shared.data(for: request),
                let http = response as? HTTPURLResponse,
                http.statusCode == 200,
                !data.isEmpty
            else { continue }
            let type = http.value(forHTTPHeaderField: "Content-Type") ?? ""
            // UIKit cannot draw SVG: keep looking for a raster icon.
            guard type.hasPrefix("image/"), !type.contains("svg") else { continue }
            return data
        }
        return nil
    }

    private func manifestIcons(_ base: URL) async -> [URL] {
        guard let url = URL(string: "/manifest.webmanifest", relativeTo: base) else { return [] }
        var request = URLRequest(url: url)
        request.timeoutInterval = 3
        guard let (data, _) = try? await URLSession.shared.data(for: request),
            let manifest = try? JSONDecoder().decode(Manifest.self, from: data),
            let icons = manifest.icons
        else { return [] }
        return icons
            .filter { ($0.type ?? "").hasPrefix("image/") && !($0.type ?? "").contains("svg") }
            .compactMap { URL(string: $0.src, relativeTo: base) }
    }
}
