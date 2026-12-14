import SwiftUI
import UIKit

/// The Expo Go design system, mirrored as is (same colors, radii, section
/// headers and content width as `apps/expo-go/ios/Client/SwiftUI/DesignSystem.swift`).
enum Design {
    /// Expo Go's `expoBlue`, unchanged.
    static let blue = Color(red: 0.0, green: 0.46, blue: 1.0)
    static let maxContentWidth: CGFloat = 600

    enum Radius {
        static let small: CGFloat = 4
        static let medium: CGFloat = 8
        static let large: CGFloat = 12
    }
}

extension Color {
    static let secondaryText = Color(.secondaryLabel)
    static let systemBackground = Color(uiColor: .systemBackground)
    static let secondarySystemBackground = Color(uiColor: .secondarySystemBackground)
    static let secondarySystemGroupedBackground = Color(uiColor: .secondarySystemGroupedBackground)
    static let systemGray4 = Color(uiColor: .systemGray4)
    static let systemGray5 = Color(uiColor: .systemGray5)
    static let systemGray6 = Color(uiColor: .systemGray6)
}

extension Font {
    static func captionMedium(_ size: CGFloat = 12) -> Font {
        .system(size: size, weight: .medium)
    }
}

extension View {
    /// The uppercase 12pt gray section header of Expo Go.
    func sectionHeaderStyle() -> some View {
        font(.captionMedium())
            .foregroundStyle(Color.secondaryText)
            .textCase(.uppercase)
    }

    /// Centers content on wide screens at Expo Go's 600pt width.
    func maxContentWidth() -> some View {
        frame(maxWidth: Design.maxContentWidth)
            .frame(maxWidth: .infinity)
    }
}

/// Haptics for the moments that deserve one: connect, failure, menu.
@MainActor
enum Haptics {
    static func tap() {
        UIImpactFeedbackGenerator(style: .light).impactOccurred()
    }

    static func success() {
        UINotificationFeedbackGenerator().notificationOccurred(.success)
    }

    static func error() {
        UINotificationFeedbackGenerator().notificationOccurred(.error)
    }
}

/// The Ruo logo mark: three bars on a brand tile.
struct RuoMark: View {
    var size: CGFloat = 40

    var body: some View {
        ZStack {
            RoundedRectangle(cornerRadius: size * 0.22, style: .continuous)
                .fill(Design.blue)
            VStack(alignment: .leading, spacing: size * 0.11) {
                bar(width: 0.47, height: 0.125, opacity: 1)
                bar(width: 0.31, height: 0.125, opacity: 0.72)
                bar(width: 0.375, height: 0.095, opacity: 0.44)
            }
        }
        .frame(width: size, height: size)
        .accessibilityHidden(true)
    }

    private func bar(width: CGFloat, height: CGFloat, opacity: Double) -> some View {
        Capsule()
            .fill(.white.opacity(opacity))
            .frame(width: size * width, height: size * height)
    }
}
