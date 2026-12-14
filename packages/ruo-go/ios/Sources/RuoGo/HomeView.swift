import SwiftUI
import UIKit

/// The Ruo Go home: open a dev server by address or from the recent list.
///
/// The QR code printed by `ruo start` opens the app through the `ruo` URL
/// scheme, so scanning needs no screen here.
struct HomeView: View {
    @Binding var address: String
    let recent: [RecentProject]
    let open: (String) -> Void
    let remove: (RecentProject) -> Void

    @FocusState private var fieldFocused: Bool
    @State private var invalid = false
    @State private var appeared = false
    @Environment(\.accessibilityReduceMotion) private var reduceMotion

    var body: some View {
        ZStack {
            RuoTheme.background.ignoresSafeArea()
            glow
            ScrollView {
                VStack(alignment: .leading, spacing: 26) {
                    header
                    connectCard
                    recentSection
                    tip
                }
                .padding(.horizontal, 20)
                .padding(.top, 8)
                .padding(.bottom, 28)
                .frame(maxWidth: 560)
                .frame(maxWidth: .infinity)
                .opacity(appeared ? 1 : 0)
                .offset(y: appeared ? 0 : 12)
            }
            .scrollDismissesKeyboard(.interactively)
            .scrollIndicators(.hidden)
        }
        .onAppear {
            guard !appeared else { return }
            if reduceMotion {
                appeared = true
            } else {
                withAnimation(.easeOut(duration: 0.35)) { appeared = true }
            }
        }
    }

    /// A soft brand glow behind the content, like the logo's light.
    private var glow: some View {
        GeometryReader { proxy in
            ZStack {
                RadialGradient(
                    colors: [RuoTheme.brand.opacity(0.20), .clear],
                    center: .topLeading,
                    startRadius: 0,
                    endRadius: proxy.size.width * 0.9
                )
                RadialGradient(
                    colors: [RuoTheme.brandBright.opacity(0.10), .clear],
                    center: .bottomTrailing,
                    startRadius: 0,
                    endRadius: proxy.size.width * 0.8
                )
            }
        }
        .ignoresSafeArea()
        .allowsHitTesting(false)
    }

    private var header: some View {
        HStack(spacing: 12) {
            RuoMark(size: 38)
            VStack(alignment: .leading, spacing: 1) {
                Text("Ruo Go")
                    .font(.system(.title2, design: .rounded, weight: .bold))
                    .foregroundStyle(RuoTheme.textPrimary)
                Text("Dev client for Ruo")
                    .font(.footnote)
                    .foregroundStyle(RuoTheme.textSecondary)
            }
            Spacer(minLength: 0)
        }
        .padding(.top, 4)
        .accessibilityElement(children: .combine)
    }

    private var connectCard: some View {
        VStack(alignment: .leading, spacing: 14) {
            HStack {
                Text("Connect to a dev server")
                    .font(.subheadline.weight(.semibold))
                    .foregroundStyle(RuoTheme.textPrimary)
                Spacer()
                Image(systemName: "dot.radiowaves.left.and.right")
                    .font(.footnote)
                    .foregroundStyle(RuoTheme.textSecondary)
                    .accessibilityHidden(true)
            }

            addressField

            Button(action: connect) {
                HStack(spacing: 8) {
                    Text("Connect")
                    Spacer()
                    Image(systemName: "arrow.right")
                }
                .frame(maxWidth: .infinity)
            }
            .buttonStyle(BrandButtonStyle())
            .disabled(address.trimmingCharacters(in: .whitespacesAndNewlines).isEmpty)

            hint
        }
        .ruoCard()
    }

    private var addressField: some View {
        HStack(spacing: 10) {
            Image(systemName: "link")
                .font(.footnote)
                .foregroundStyle(fieldFocused ? RuoTheme.brand : RuoTheme.textSecondary)
                .accessibilityHidden(true)

            TextField("ruo://machine:port", text: $address)
                .font(.system(.subheadline, design: .monospaced))
                .foregroundStyle(RuoTheme.textPrimary)
                .textInputAutocapitalization(.never)
                .autocorrectionDisabled()
                .keyboardType(.URL)
                .submitLabel(.go)
                .focused($fieldFocused)
                .onSubmit(connect)
                .onChange(of: address) { _, _ in invalid = false }
                .accessibilityLabel("Dev server address")

            if !address.isEmpty {
                Button {
                    address = ""
                    invalid = false
                    Haptics.tap()
                } label: {
                    Image(systemName: "xmark.circle.fill")
                        .foregroundStyle(RuoTheme.textSecondary)
                }
                .accessibilityLabel("Clear address")
            }

            Button {
                if let text = UIPasteboard.general.string {
                    address = text.trimmingCharacters(in: .whitespacesAndNewlines)
                    Haptics.tap()
                }
            } label: {
                Image(systemName: "doc.on.clipboard")
                    .font(.footnote)
                    .foregroundStyle(RuoTheme.textSecondary)
            }
            .accessibilityLabel("Paste address")
        }
        .padding(.horizontal, 14)
        .padding(.vertical, 12)
        .background(
            RuoTheme.field,
            in: RoundedRectangle(cornerRadius: 14, style: .continuous)
        )
        .overlay(
            RoundedRectangle(cornerRadius: 14, style: .continuous)
                .strokeBorder(
                    invalid ? RuoTheme.danger : (fieldFocused ? RuoTheme.brand : RuoTheme.stroke),
                    lineWidth: fieldFocused || invalid ? 1.5 : 1
                )
        )
        .animation(.snappy(duration: 0.2), value: fieldFocused)
        .animation(.snappy(duration: 0.2), value: invalid)
    }

    @ViewBuilder
    private var hint: some View {
        if invalid {
            Label("That address is not a Ruo URL.", systemImage: "exclamationmark.triangle.fill")
                .font(.caption.weight(.medium))
                .foregroundStyle(RuoTheme.danger)
                .transition(.opacity.combined(with: .move(edge: .top)))
        } else {
            HStack(alignment: .firstTextBaseline, spacing: 6) {
                Image(systemName: "qrcode.viewfinder")
                Text("Scan the QR code from ruo start, or enter its address.")
            }
            .font(.caption)
            .foregroundStyle(RuoTheme.textSecondary)
        }
    }

    private var recentSection: some View {
        VStack(alignment: .leading, spacing: 12) {
            HStack(spacing: 8) {
                Text("Recent")
                    .font(.headline)
                    .foregroundStyle(RuoTheme.textPrimary)
                if !recent.isEmpty {
                    Text("\(recent.count)")
                        .font(.caption2.weight(.bold).monospacedDigit())
                        .foregroundStyle(RuoTheme.textSecondary)
                        .padding(.horizontal, 7)
                        .padding(.vertical, 2)
                        .background(Capsule().fill(RuoTheme.field))
                }
                Spacer()
            }

            if recent.isEmpty {
                emptyState
            } else {
                VStack(spacing: 10) {
                    ForEach(recent) { project in
                        RecentRow(
                            project: project,
                            open: { open(project.address) },
                            remove: { remove(project) }
                        )
                    }
                }
                .animation(.snappy, value: recent.count)
            }
        }
    }

    private var emptyState: some View {
        VStack(spacing: 10) {
            ZStack {
                Circle()
                    .fill(RuoTheme.brand.opacity(0.12))
                    .frame(width: 52, height: 52)
                Image(systemName: "terminal")
                    .font(.system(size: 20, weight: .semibold))
                    .foregroundStyle(RuoTheme.brand)
            }
            Text("No projects yet")
                .font(.subheadline.weight(.semibold))
                .foregroundStyle(RuoTheme.textPrimary)
            Text("Open a dev server and it lands here, one tap away.")
                .font(.caption)
                .foregroundStyle(RuoTheme.textSecondary)
                .multilineTextAlignment(.center)
        }
        .frame(maxWidth: .infinity)
        .padding(.vertical, 26)
        .padding(.horizontal, 16)
        .background(
            RoundedRectangle(cornerRadius: 20, style: .continuous)
                .strokeBorder(
                    RuoTheme.stroke,
                    style: StrokeStyle(lineWidth: 1, dash: [6, 6])
                )
        )
    }

    private var tip: some View {
        HStack(alignment: .top, spacing: 10) {
            Image(systemName: "wifi")
                .font(.footnote.weight(.semibold))
                .foregroundStyle(RuoTheme.brand)
                .padding(.top, 1)
            Text("Ruo Go needs the same Wi-Fi as your computer, with ruo start running.")
                .font(.caption)
                .foregroundStyle(RuoTheme.textSecondary)
                .fixedSize(horizontal: false, vertical: true)
            Spacer(minLength: 0)
        }
        .padding(.horizontal, 4)
    }

    private func connect() {
        fieldFocused = false
        let text = address.trimmingCharacters(in: .whitespacesAndNewlines)
        guard ruoWebURL(from: text) != nil else {
            withAnimation(.snappy) { invalid = true }
            Haptics.error()
            return
        }
        invalid = false
        Haptics.success()
        open(text)
    }
}

/// One recently opened dev server: open it, or remove it from the menu.
private struct RecentRow: View {
    let project: RecentProject
    let open: () -> Void
    let remove: () -> Void

    var body: some View {
        HStack(spacing: 0) {
            Button(action: open) {
                HStack(spacing: 12) {
                    ProjectTile(address: project.address)
                    VStack(alignment: .leading, spacing: 3) {
                        Text(host)
                            .font(.subheadline.weight(.semibold))
                            .foregroundStyle(RuoTheme.textPrimary)
                            .lineLimit(1)
                        Text(project.address)
                            .font(.caption2.monospaced())
                            .foregroundStyle(RuoTheme.textSecondary)
                            .lineLimit(1)
                            .truncationMode(.middle)
                    }
                    Spacer(minLength: 8)
                    Text(project.openedAt, style: .relative)
                        .font(.caption2)
                        .foregroundStyle(RuoTheme.textSecondary)
                }
                .contentShape(Rectangle())
            }
            .buttonStyle(PressableCard())

            Menu {
                Button(role: .destructive, action: remove) {
                    Label("Remove", systemImage: "trash")
                }
            } label: {
                Image(systemName: "ellipsis")
                    .font(.footnote.weight(.semibold))
                    .foregroundStyle(RuoTheme.textSecondary)
                    .frame(width: 34, height: 34)
                    .contentShape(Rectangle())
            }
            .accessibilityLabel("More options for \(host)")
        }
        .padding(.leading, 12)
        .padding(.trailing, 8)
        .padding(.vertical, 10)
        .background(
            RuoTheme.surface,
            in: RoundedRectangle(cornerRadius: 18, style: .continuous)
        )
        .overlay(
            RoundedRectangle(cornerRadius: 18, style: .continuous)
                .strokeBorder(RuoTheme.stroke, lineWidth: 1)
        )
    }

    private var host: String {
        URLComponents(string: project.address)?.host ?? project.address
    }
}
