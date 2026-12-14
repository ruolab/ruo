import SwiftUI
import UIKit

/// Ruo Go design tokens: brand color, adaptive surfaces and text colors.
enum RuoTheme {
    /// The Ruo indigo, as in the logo mark (#4630EB).
    static let brand = Color(red: 0.275, green: 0.188, blue: 0.922)
    /// A lighter brand tone for gradients and glows (#7C5CFF).
    static let brandBright = Color(red: 0.486, green: 0.361, blue: 1)

    static let brandGradient = LinearGradient(
        colors: [brandBright, brand],
        startPoint: .topLeading,
        endPoint: .bottomTrailing
    )

    /// The gradient behind text-bearing controls: deep enough for white text.
    static let actionGradient = LinearGradient(
        colors: [Color(red: 0.357, green: 0.271, blue: 0.961), brand],
        startPoint: .topLeading,
        endPoint: .bottomTrailing
    )

    static let background = adaptive(light: 0xF6F5FA, dark: 0x0A0911)
    static let surface = adaptive(light: 0xFFFFFF, dark: 0x14121D)
    static let field = adaptive(light: 0xF1F0F6, dark: 0x1C1928)
    static let stroke = adaptive(light: 0xE5E2EE, dark: 0x2A2639)
    static let textPrimary = adaptive(light: 0x161320, dark: 0xF5F3FA)
    static let textSecondary = adaptive(light: 0x6E6880, dark: 0x9E97B5)
    static let danger = adaptive(light: 0xD92B3B, dark: 0xFF6B76)

    static let cardRadius: CGFloat = 24

    /// A color that follows the system light/dark appearance.
    private static func adaptive(light: UInt32, dark: UInt32) -> Color {
        Color(uiColor: UIColor { traits in
            UIColor(hex: traits.userInterfaceStyle == .dark ? dark : light)
        })
    }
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
