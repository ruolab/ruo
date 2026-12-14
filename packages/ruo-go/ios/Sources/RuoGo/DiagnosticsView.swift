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

    private var rows: [(label: String, value: String)] {
        [
            ("App", "Ruo Go \(version)"),
            ("Renderer", "WebView"),
            ("Python", PythonRuntime.version),
            ("Address", address),
            ("Recent projects", "\(recentCount)"),
            ("Device", UIDevice.current.model),
            ("System", "\(UIDevice.current.systemName) \(UIDevice.current.systemVersion)"),
        ]
    }

    private var report: String {
        rows.map { "\($0.label): \($0.value)" }.joined(separator: "\n")
    }

    var body: some View {
        NavigationStack {
            ScrollView {
                VStack(spacing: 20) {
                    VStack(alignment: .leading, spacing: 12) {
                        Text("environment")
                            .sectionHeaderStyle()
                        VStack(spacing: 0) {
                            ForEach(Array(rows.enumerated()), id: \.offset) { index, row in
                                HStack(alignment: .firstTextBaseline, spacing: 12) {
                                    Text(row.label)
                                        .font(.subheadline)
                                        .foregroundStyle(.secondary)
                                    Spacer(minLength: 8)
                                    Text(row.value)
                                        .font(.system(.footnote, design: .monospaced))
                                        .multilineTextAlignment(.trailing)
                                }
                                .padding(.vertical, 10)
                                if index < rows.count - 1 {
                                    Divider()
                                }
                            }
                        }
                        .padding(.horizontal)
                        .background(Color.secondarySystemBackground)
                        .clipShape(RoundedRectangle(cornerRadius: Design.Radius.large))

                        Button {
                            UIPasteboard.general.string = report
                            Haptics.tap()
                            copied = true
                        } label: {
                            Text(copied ? "Copied" : "Copy Diagnostics")
                                .font(.subheadline)
                                .fontWeight(.medium)
                                .foregroundStyle(Design.blue)
                        }
                    }
                }
                .maxContentWidth()
                .padding()
            }
            .background(Color.systemBackground)
            .navigationTitle("Diagnostics")
        }
    }
}
