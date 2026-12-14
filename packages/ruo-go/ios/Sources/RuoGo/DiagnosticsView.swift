import SwiftUI
import UIKit

/// The Diagnostics tab: what the shell knows, ready to paste in a bug report.
struct DiagnosticsView: View {
    let address: String
    let recentCount: Int
    @State private var copied = false

    private var version: String {
        let short = Bundle.main.object(forInfoDictionaryKey: "CFBundleShortVersionString") as? String ?? "dev"
        let build = Bundle.main.object(forInfoDictionaryKey: "CFBundleVersion") as? String
        return build.map { "\(short) (\($0))" } ?? short
    }

    private var report: String {
        """
        Client Version: \(version)
        Embedded Python: \(PythonRuntime.version)
        Address: \(address)
        Recent projects: \(recentCount)
        Device: \(UIDevice.current.model), \(UIDevice.current.systemName) \(UIDevice.current.systemVersion)
        """
    }

    var body: some View {
        NavigationStack {
            ScrollView {
                VStack(spacing: 16) {
                    DiagnosticCard(title: "Environment") {
                        InfoRow(label: "Client Version", value: version)
                        Divider()
                        InfoRow(label: "Address", value: address)
                        Divider()
                        InfoRow(label: "Recent projects", value: "\(recentCount)")
                    }

                    DiagnosticCard(title: "Runtime") {
                        InfoRow(label: "Embedded Python", value: PythonRuntime.version)
                        Divider()
                        InfoRow(label: "Renderer", value: "Toga, WebView fallback")
                        Divider()
                        InfoRow(label: "Device", value: UIDevice.current.model)
                        Divider()
                        InfoRow(
                            label: "System",
                            value: "\(UIDevice.current.systemName) \(UIDevice.current.systemVersion)"
                        )
                    }

                    Button {
                        UIPasteboard.general.string = report
                        Haptics.tap()
                        copied = true
                    } label: {
                        Text(copied ? "Copied" : "Copy Build Info")
                            .frame(maxWidth: .infinity)
                            .padding()
                            .background(Color.secondarySystemBackground)
                            .foregroundStyle(.primary)
                            .clipShape(RoundedRectangle(cornerRadius: Design.Radius.large))
                    }
                    .buttonStyle(.plain)
                }
                .maxContentWidth()
                .padding()
            }
            .background(Color.systemBackground)
            .navigationTitle("Diagnostics")
        }
    }
}

private struct DiagnosticCard<Content: View>: View {
    let title: String
    @ViewBuilder var content: Content

    var body: some View {
        VStack(alignment: .leading, spacing: 8) {
            Text(title)
                .font(.headline)
                .foregroundStyle(.primary)
            content
        }
        .padding()
        .frame(maxWidth: .infinity, alignment: .leading)
        .background(Color.secondarySystemBackground)
        .clipShape(RoundedRectangle(cornerRadius: Design.Radius.large))
    }
}

private struct InfoRow: View {
    let label: String
    let value: String

    var body: some View {
        HStack(alignment: .firstTextBaseline, spacing: 12) {
            Text(label)
                .font(.subheadline)
                .foregroundStyle(.secondary)
            Spacer(minLength: 8)
            Text(value)
                .font(.system(.footnote, design: .monospaced))
                .multilineTextAlignment(.trailing)
        }
    }
}
