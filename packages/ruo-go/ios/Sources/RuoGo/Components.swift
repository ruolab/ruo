import SwiftUI
import UIKit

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

/// The Ruo logo mark: three bars on a brand gradient tile.
struct RuoMark: View {
    var size: CGFloat = 40

    var body: some View {
        ZStack {
            RoundedRectangle(cornerRadius: size * 0.22, style: .continuous)
                .fill(RuoTheme.brandGradient)
                .shadow(color: RuoTheme.brand.opacity(0.35), radius: size * 0.3, y: size * 0.12)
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

/// The gradient tile and initials of a dev server, colored by its address.
struct ProjectTile: View {
    let address: String
    var size: CGFloat = 44

    var body: some View {
        ZStack {
            RoundedRectangle(cornerRadius: size * 0.3, style: .continuous)
                .fill(gradient)
            Text(initials)
                .font(.system(size: size * 0.32, weight: .bold, design: .rounded))
                .foregroundStyle(.white)
        }
        .frame(width: size, height: size)
        .accessibilityHidden(true)
    }

    private var host: String {
        URLComponents(string: address)?.host ?? address
    }

    private var initials: String {
        guard host.range(of: #"^\d{1,3}(\.\d{1,3}){3}$"#, options: .regularExpression) != nil
        else {
            let words = host.split(whereSeparator: { $0 == "." || $0 == "-" })
            let letters = words.compactMap(\.first).prefix(2)
            return letters.isEmpty ? "R" : String(letters).uppercased()
        }
        // An IP reads better by its last octet: 192.168.1.72 -> 72.
        return String(host.split(separator: ".").last ?? "IP")
    }

    /// A stable hue per address: the same server keeps its color.
    private var gradient: LinearGradient {
        var hash: UInt64 = 0xcbf2_9ce4_8422_2325
        for byte in address.utf8 {
            hash ^= UInt64(byte)
            hash = hash &* 0x100_0000_01b3
        }
        let hue = Double(hash % 360) / 360
        return LinearGradient(
            colors: [
                Color(hue: hue, saturation: 0.65, brightness: 0.95),
                Color(hue: (hue + 0.07).truncatingRemainder(dividingBy: 1), saturation: 0.8, brightness: 0.62),
            ],
            startPoint: .topLeading,
            endPoint: .bottomTrailing
        )
    }
}

/// The shared card look: surface, hairline border, soft shadow.
private struct RuoCard: ViewModifier {
    var padding: CGFloat

    func body(content: Content) -> some View {
        content
            .padding(padding)
            .background(
                RuoTheme.surface,
                in: RoundedRectangle(cornerRadius: RuoTheme.cardRadius, style: .continuous)
            )
            .overlay(
                RoundedRectangle(cornerRadius: RuoTheme.cardRadius, style: .continuous)
                    .strokeBorder(RuoTheme.stroke, lineWidth: 1)
            )
            .shadow(color: .black.opacity(0.05), radius: 22, y: 10)
    }
}

extension View {
    /// Wraps the view in the Ruo Go card style.
    func ruoCard(padding: CGFloat = 18) -> some View {
        modifier(RuoCard(padding: padding))
    }
}

/// A scale-down press effect for tappable cards.
struct PressableCard: ButtonStyle {
    func makeBody(configuration: Configuration) -> some View {
        configuration.label
            .scaleEffect(configuration.isPressed ? 0.975 : 1)
            .opacity(configuration.isPressed ? 0.9 : 1)
            .animation(.snappy(duration: 0.18), value: configuration.isPressed)
    }
}

/// The filled brand button.
struct BrandButtonStyle: ButtonStyle {
    @Environment(\.isEnabled) private var isEnabled

    func makeBody(configuration: Configuration) -> some View {
        configuration.label
            .font(.subheadline.weight(.semibold))
            .foregroundStyle(.white)
            .padding(.horizontal, 16)
            .padding(.vertical, 13)
            .background(
                RuoTheme.actionGradient,
                in: RoundedRectangle(cornerRadius: 14, style: .continuous)
            )
            .opacity(isEnabled ? (configuration.isPressed ? 0.85 : 1) : 0.45)
            .scaleEffect(configuration.isPressed ? 0.985 : 1)
            .animation(.snappy(duration: 0.18), value: configuration.isPressed)
    }
}

/// The quiet secondary button.
struct QuietButtonStyle: ButtonStyle {
    func makeBody(configuration: Configuration) -> some View {
        configuration.label
            .font(.subheadline.weight(.semibold))
            .foregroundStyle(RuoTheme.textPrimary)
            .padding(.horizontal, 16)
            .padding(.vertical, 13)
            .background(
                RuoTheme.field,
                in: RoundedRectangle(cornerRadius: 14, style: .continuous)
            )
            .opacity(configuration.isPressed ? 0.7 : 1)
            .scaleEffect(configuration.isPressed ? 0.985 : 1)
            .animation(.snappy(duration: 0.18), value: configuration.isPressed)
    }
}
