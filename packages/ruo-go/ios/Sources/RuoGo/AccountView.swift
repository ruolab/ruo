import SwiftUI
import UIKit

/// The account sheet, as in Expo Go's header button.
///
/// Ruo has no account server yet, so this is the local profile of the
/// client: who it is, what it runs, and where to find Ruo.
struct AccountSheet: View {
    @Environment(\.dismiss) private var dismiss

    private var version: String {
        let short = Bundle.main.object(forInfoDictionaryKey: "CFBundleShortVersionString") as? String ?? "dev"
        let build = Bundle.main.object(forInfoDictionaryKey: "CFBundleVersion") as? String
        return build.map { "\(short) (\($0))" } ?? short
    }

    var body: some View {
        NavigationStack {
            List {
                Section {
                    HStack(spacing: 14) {
                        RuoMark(size: 56)
                        VStack(alignment: .leading, spacing: 2) {
                            Text("Ruo Go")
                                .font(.headline)
                            Text("Not signed in")
                                .font(.subheadline)
                                .foregroundStyle(.secondary)
                        }
                    }
                    .padding(.vertical, 6)
                }

                Section {
                    LabeledContent("Client Version", value: version)
                    LabeledContent("Embedded Python", value: PythonRuntime.version)
                }

                Section {
                    Link(destination: URL(string: "https://github.com/ruolab/ruo")!) {
                        Label("Ruo on GitHub", systemImage: "link")
                    }
                    Button {
                        if let url = URL(string: UIApplication.openSettingsURLString) {
                            UIApplication.shared.open(url)
                        }
                    } label: {
                        Label("App Settings", systemImage: "gearshape")
                    }
                }
            }
            .navigationTitle("Account")
            .navigationBarTitleDisplayMode(.inline)
            .toolbar {
                ToolbarItem(placement: .confirmationAction) {
                    Button("Done") { dismiss() }
                }
            }
        }
    }
}
