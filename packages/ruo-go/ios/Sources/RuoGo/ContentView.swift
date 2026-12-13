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

    func makeUIView(context: Context) -> WKWebView {
        let view = WKWebView()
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
        Coordinator()
    }

    final class Coordinator {
        var lastReload = 0
    }
}

struct ContentView: View {
    @AppStorage("ruo.address") private var address = "ruo://127.0.0.1:8000"
    @State private var target: URL?
    @State private var reloadToken = 0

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
            if let target {
                RuoWebView(url: target, reloadToken: reloadToken)
            } else {
                Text("Enter the ruo:// address printed by `ruo start`.")
                    .font(.footnote)
                    .foregroundStyle(.secondary)
                Spacer()
            }
        }
        .padding(.top)
        .onAppear {
            if target == nil {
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
