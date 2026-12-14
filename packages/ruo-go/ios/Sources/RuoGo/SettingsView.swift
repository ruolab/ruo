import SwiftUI
import UIKit

/// The appearance the app renders in, as in Expo Go's settings.
enum Appearance: String, CaseIterable, Identifiable {
    case system
    case light
    case dark

    var id: String { rawValue }

    var colorScheme: ColorScheme? {
        switch self {
        case .system: return nil
        case .light: return .light
        case .dark: return .dark
        }
    }
}

/// The Settings tab: theme, tool menu gestures and app info.
struct SettingsView: View {
    @Binding var appearance: Appearance
    @AppStorage("ruo.shake") private var shakeMenu = true

    private var version: String {
        let short = Bundle.main.object(forInfoDictionaryKey: "CFBundleShortVersionString") as? String ?? "dev"
        let build = Bundle.main.object(forInfoDictionaryKey: "CFBundleVersion") as? String
        return build.map { "\(short) (\($0))" } ?? short
    }

    private var buildInfo: String {
        "Client Version: \(version)\nEmbedded Python: \(PythonRuntime.version)"
    }

    var body: some View {
        NavigationStack {
            ScrollView {
                VStack(spacing: 24) {
                    themeBlock
                    gesturesBlock
                    appInfoBlock
                }
                .maxContentWidth()
                .padding()
            }
            .background(Color.systemBackground)
            .navigationTitle("Settings")
        }
    }

    private var themeBlock: some View {
        VStack(alignment: .leading, spacing: 16) {
            Text("Theme")
                .font(.headline)
                .foregroundStyle(.primary)

            VStack(spacing: 0) {
                ThemeOption(
                    icon: "circle.lefthalf.filled.righthalf.striped.horizontal",
                    title: "Automatic",
                    isSelected: appearance == .system
                ) { appearance = .system }
                Divider()
                ThemeOption(icon: "sun.max", title: "Light", isSelected: appearance == .light) {
                    appearance = .light
                }
                Divider()
                ThemeOption(icon: "moon", title: "Dark", isSelected: appearance == .dark) {
                    appearance = .dark
                }
            }
            .background(Color.secondarySystemBackground)
            .clipShape(RoundedRectangle(cornerRadius: Design.Radius.large))

            Text("Automatic follows your device's system appearance.")
                .font(.caption)
                .foregroundStyle(.secondary)
        }
    }

    private var gesturesBlock: some View {
        VStack(alignment: .leading, spacing: 16) {
            Text("Tool Menu Gestures")
                .font(.headline)
                .foregroundStyle(.primary)

            Toggle(isOn: $shakeMenu) {
                Label("Shake device", systemImage: "iphone.radiowaves.left.and.right")
                    .font(.body)
                    .foregroundStyle(.primary)
            }
            .tint(Design.blue)
            .padding()
            .background(Color.secondarySystemBackground)
            .clipShape(RoundedRectangle(cornerRadius: Design.Radius.large))

            Text("Selected gestures will open the tool menu.")
                .font(.caption)
                .foregroundStyle(.secondary)
        }
    }

    private var appInfoBlock: some View {
        VStack(alignment: .leading, spacing: 16) {
            Text("App Info")
                .font(.headline)
                .foregroundStyle(.primary)

            VStack(spacing: 0) {
                AppInfoRow(label: "Client Version", value: version)
                Divider()
                AppInfoRow(label: "Embedded Python", value: PythonRuntime.version)
            }
            .background(Color.secondarySystemBackground)
            .clipShape(RoundedRectangle(cornerRadius: Design.Radius.large))

            Button {
                UIPasteboard.general.string = buildInfo
                Haptics.tap()
            } label: {
                Text("Copy Build Info")
                    .frame(maxWidth: .infinity)
                    .padding()
                    .background(Color.secondarySystemBackground)
                    .foregroundStyle(.primary)
                    .clipShape(RoundedRectangle(cornerRadius: Design.Radius.large))
            }
            .buttonStyle(.plain)
        }
    }
}

private struct ThemeOption: View {
    let icon: String
    let title: String
    let isSelected: Bool
    let action: () -> Void

    var body: some View {
        Button(action: action) {
            HStack(spacing: 12) {
                Image(systemName: icon)
                    .frame(width: 24)
                Text(title)
                    .foregroundStyle(.primary)
                Spacer()
                if isSelected {
                    Image(systemName: "checkmark")
                        .fontWeight(.semibold)
                        .foregroundStyle(Design.blue)
                }
            }
            .padding()
            .contentShape(Rectangle())
        }
        .buttonStyle(.plain)
        .accessibilityAddTraits(isSelected ? .isSelected : [])
    }
}

private struct AppInfoRow: View {
    let label: String
    let value: String

    var body: some View {
        HStack {
            Text(label)
                .font(.body)
                .foregroundStyle(.primary)
            Spacer()
            Text(value)
                .font(.system(.footnote, design: .monospaced))
                .foregroundStyle(.secondary)
        }
        .padding()
    }
}
