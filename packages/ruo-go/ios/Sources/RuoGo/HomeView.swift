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

    var body: some View {
        NavigationStack {
            List {
                Section {
                    addressRow
                    connectButton
                } header: {
                    Text("Dev server").textCase(nil)
                } footer: {
                    footer
                }

                Section {
                    if recent.isEmpty {
                        emptyState
                    } else {
                        ForEach(recent) { project in
                            RecentRow(project: project, open: { open(project.address) })
                                .swipeActions(edge: .trailing, allowsFullSwipe: true) {
                                    Button(role: .destructive) {
                                        remove(project)
                                    } label: {
                                        Label("Delete", systemImage: "trash")
                                    }
                                }
                        }
                    }
                } header: {
                    Text("Recent").textCase(nil)
                } footer: {
                    Text("Ruo Go and ruo start must be on the same Wi-Fi.")
                }
            }
            .listStyle(.insetGrouped)
            .scrollDismissesKeyboard(.interactively)
            .navigationTitle("Ruo Go")
        }
    }

    /// The address, read like a terminal prompt: the signature of a dev tool.
    private var addressRow: some View {
        HStack(spacing: 10) {
            Text(">")
                .font(.system(.subheadline, design: .monospaced))
                .foregroundStyle(fieldFocused ? RuoTheme.brand : .secondary)
                .accessibilityHidden(true)

            TextField("ruo://machine:port", text: $address)
                .font(.system(.body, design: .monospaced))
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
                } label: {
                    Image(systemName: "xmark.circle.fill")
                        .foregroundStyle(.tertiary)
                        .frame(width: 32, height: 32)
                        .contentShape(Rectangle())
                }
                .buttonStyle(.borderless)
                .accessibilityLabel("Clear address")
            }

            Button {
                if let text = UIPasteboard.general.string {
                    address = text.trimmingCharacters(in: .whitespacesAndNewlines)
                    Haptics.tap()
                }
            } label: {
                Image(systemName: "doc.on.clipboard")
                    .foregroundStyle(.secondary)
                    .frame(width: 32, height: 32)
                    .contentShape(Rectangle())
            }
            .buttonStyle(.borderless)
            .accessibilityLabel("Paste address")
        }
    }

    private var connectButton: some View {
        Button(action: connect) {
            Text("Connect")
                .font(.body.weight(.semibold))
                .frame(maxWidth: .infinity)
        }
        .tint(RuoTheme.brand)
        .disabled(address.trimmingCharacters(in: .whitespacesAndNewlines).isEmpty)
    }

    @ViewBuilder
    private var footer: some View {
        if invalid {
            Label("That address is not a Ruo URL.", systemImage: "exclamationmark.triangle.fill")
                .foregroundStyle(RuoTheme.danger)
        } else {
            Text("Scan the QR code printed by ruo start, or enter its address.")
        }
    }

    private var emptyState: some View {
        ContentUnavailableView {
            Label {
                Text("No projects yet")
            } icon: {
                RuoMark(size: 34)
            }
        } description: {
            Text("Open a dev server and it shows up here.")
        }
        .listRowSeparator(.hidden)
    }

    private func connect() {
        fieldFocused = false
        let text = address.trimmingCharacters(in: .whitespacesAndNewlines)
        guard ruoWebURL(from: text) != nil else {
            withAnimation { invalid = true }
            Haptics.error()
            return
        }
        invalid = false
        Haptics.success()
        open(text)
    }
}

/// One recently opened dev server: open it.
private struct RecentRow: View {
    let project: RecentProject
    let open: () -> Void

    var body: some View {
        Button(action: open) {
            HStack(spacing: 12) {
                Image(systemName: "terminal")
                    .font(.system(size: 14, weight: .semibold))
                    .foregroundStyle(.secondary)
                    .frame(width: 30, height: 30)
                    .background(
                        Color(uiColor: .tertiarySystemFill),
                        in: RoundedRectangle(cornerRadius: 7, style: .continuous)
                    )
                    .accessibilityHidden(true)

                VStack(alignment: .leading, spacing: 2) {
                    Text(host)
                        .font(.body)
                        .foregroundStyle(.primary)
                        .lineLimit(1)
                    Text(project.address)
                        .font(.system(.caption, design: .monospaced))
                        .foregroundStyle(.secondary)
                        .lineLimit(1)
                        .truncationMode(.middle)
                }
                .layoutPriority(1)

                Spacer(minLength: 8)

                Text(project.openedAt, style: .relative)
                    .font(.caption2)
                    .foregroundStyle(.secondary)
                    .lineLimit(1)
                    .fixedSize(horizontal: true, vertical: false)
            }
            .contentShape(Rectangle())
        }
        .accessibilityHint("Opens this dev server")
    }

    private var host: String {
        URLComponents(string: project.address)?.host ?? project.address
    }
}
