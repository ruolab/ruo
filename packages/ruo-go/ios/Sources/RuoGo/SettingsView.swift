import SwiftUI
import UIKit

/// The appearance the app renders in, as in Expo Go's settings.
enum Appearance: String, CaseIterable, Identifiable {
    case system
    case light
    case dark

    var id: String { rawValue }

    var title: String {
        switch self {
        case .system: return "System"
        case .light: return "Light"
        case .dark: return "Dark"
        }
    }

    var colorScheme: ColorScheme? {
        switch self {
        case .system: return nil
        case .light: return .light
        case .dark: return .dark
        }
    }
}

/// The Settings tab: appearance, history, permissions and the version.
struct SettingsView: View {
    @Binding var appearance: Appearance
    let clearRecent: () -> Void

    private var version: String {
        let short = Bundle.main.object(forInfoDictionaryKey: "CFBundleShortVersionString") as? String ?? "dev"
        let build = Bundle.main.object(forInfoDictionaryKey: "CFBundleVersion") as? String
        return build.map { "\(short) (\($0))" } ?? short
    }

    var body: some View {
        NavigationStack {
            List {
                Section("Appearance") {
                    ForEach(Appearance.allCases) { option in
                        Button {
                            appearance = option
                            Haptics.tap()
                        } label: {
                            HStack {
                                Text(option.title)
                                    .foregroundStyle(.primary)
                                Spacer()
                                if appearance == option {
                                    Image(systemName: "checkmark")
                                        .fontWeight(.semibold)
                                        .foregroundStyle(Design.blue)
                                }
                            }
                        }
                    }
                }

                Section("History") {
                    Button("Clear Recently Opened", role: .destructive) {
                        clearRecent()
                    }
                }

                Section("Permissions") {
                    settingsRow("Camera")
                    settingsRow("Local Network")
                }

                Section("About") {
                    LabeledContent("Version", value: version)
                    Link("Ruo on GitHub", destination: URL(string: "https://github.com/ruolab/ruo")!)
                }
            }
            .navigationTitle("Settings")
        }
    }

    private func settingsRow(_ title: String) -> some View {
        Button {
            if let url = URL(string: UIApplication.openSettingsURLString) {
                UIApplication.shared.open(url)
            }
        } label: {
            HStack {
                Text(title)
                    .foregroundStyle(.primary)
                Spacer()
                Image(systemName: "chevron.right")
                    .font(.footnote.weight(.semibold))
                    .foregroundStyle(.tertiary)
            }
        }
        .accessibilityHint("Opens the system settings")
    }
}
