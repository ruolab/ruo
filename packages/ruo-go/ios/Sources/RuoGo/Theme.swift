import SwiftUI
import UIKit

/// Ruo Go design tokens: the brand colors and the shared bits.
enum RuoTheme {
    /// The Ruo indigo, as in the logo (#4630EB), brightened in dark mode
    /// so tinted text keeps its contrast on dark surfaces.
    static let brand = Color(uiColor: UIColor { traits in
        traits.userInterfaceStyle == .dark ? UIColor(hex: 0xA594FF) : UIColor(hex: 0x4630EB)
    })
    /// The logo tile color, unchanged in both appearances.
    static let mark = Color(hex: 0x4630EB)
    static let danger = Color(uiColor: .systemRed)
}

extension UIColor {
    /// A color from a 0xRRGGBB value.
    convenience init(hex: UInt32) {
        self.init(
            red: CGFloat((hex >> 16) & 0xFF) / 255,
            green: CGFloat((hex >> 8) & 0xFF) / 255,
            blue: CGFloat(hex & 0xFF) / 255,
            alpha: 1
        )
    }
}

extension Color {
    /// A color from a 0xRRGGBB value.
    init(hex: UInt32) {
        self.init(uiColor: UIColor(hex: hex))
    }
}

/// The Ruo logo mark: three bars on a brand tile.
struct RuoMark: View {
    var size: CGFloat = 40

    var body: some View {
        ZStack {
            RoundedRectangle(cornerRadius: size * 0.22, style: .continuous)
                .fill(RuoTheme.mark)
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
