import SwiftUI

/// The opened project, full screen, with Go chrome kept out of the way.
struct DestinationView: View {
    let url: URL
    let close: () -> Void
    @State private var error: String?
    @State private var reloadToken = 0

    var body: some View {
        ZStack(alignment: .topTrailing) {
            RuoWebView(url: url, reloadToken: reloadToken, error: $error)
                .ignoresSafeArea()

            HStack(spacing: 4) {
                Button(action: close) {
                    Image(systemName: "house.fill")
                }
                Button {
                    reloadToken += 1
                } label: {
                    Image(systemName: "arrow.clockwise")
                }
            }
            .font(.callout)
            .padding(8)
            .background(.ultraThinMaterial, in: Capsule())
            .padding(10)
            .opacity(error == nil ? 0.7 : 0)

            if let error {
                VStack(spacing: 12) {
                    Image(systemName: "wifi.exclamationmark")
                        .font(.title)
                    Text(error)
                        .font(.footnote)
                        .multilineTextAlignment(.center)
                    HStack(spacing: 12) {
                        Button("Retry") {
                            reloadToken += 1
                        }
                        .buttonStyle(.borderedProminent)
                        Button("Home", role: .cancel, action: close)
                            .buttonStyle(.bordered)
                    }
                }
                .padding()
                .background(.regularMaterial, in: RoundedRectangle(cornerRadius: 16))
                .padding()
                .frame(maxWidth: .infinity, maxHeight: .infinity)
            }
        }
    }
}
