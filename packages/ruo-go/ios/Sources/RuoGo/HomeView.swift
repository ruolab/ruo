import SwiftUI
import UIKit

/// The Ruo Go home: scan a QR code, reopen a recent project, connect to a
/// server found on the network, or type an address.
struct HomeView: View {
    @Binding var address: String
    let recent: [RecentProject]
    let open: (String) -> Void
    let remove: (RecentProject) -> Void

    @FocusState private var fieldFocused: Bool
    @StateObject private var discovery = ServerDiscovery()
    @State private var invalid = false
    @State private var scanning = false
    @State private var pendingScan: String?

    var body: some View {
        NavigationStack {
            List {
                Section {
                    scanButton
                } footer: {
                    Text("Point the camera at the QR code printed by ruo start.")
                }

                Section {
                    if discovery.searching, discovery.servers.isEmpty {
                        searchingRow
                    } else if discovery.servers.isEmpty {
                        Text("No Ruo server found.")
                            .font(.subheadline)
                            .foregroundStyle(.secondary)
                    } else {
                        ForEach(discovery.servers) { server in
                            Button {
                                open(server.address)
                            } label: {
                                ServerRow(server: server)
                            }
                        }
                    }
                } header: {
                    Text("On this network").textCase(nil)
                } footer: {
                    Text("Servers running ruo start on the same Wi-Fi appear here.")
                }

                Section {
                    if recent.isEmpty {
                        Text("Projects you open show up here.")
                            .font(.subheadline)
                            .foregroundStyle(.secondary)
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
                }

                Section {
                    addressRow
                    connectButton
                } header: {
                    Text("Dev server").textCase(nil)
                } footer: {
                    footer
                }
            }
            .listStyle(.insetGrouped)
            .scrollDismissesKeyboard(.interactively)
            .refreshable { await discovery.search() }
            .task { await discovery.search() }
            .navigationTitle("Ruo Go")
        }
        .fullScreenCover(isPresented: $scanning, onDismiss: openPendingScan) {
            ScannerSheet { code in
                pendingScan = code
                scanning = false
            }
        }
    }

    private var scanButton: some View {
        Button {
            scanning = true
        } label: {
            Label("Scan QR Code", systemImage: "qrcode.viewfinder")
                .frame(maxWidth: .infinity)
        }
        .buttonStyle(.borderedProminent)
        .controlSize(.large)
        .tint(RuoTheme.brand)
        .listRowInsets(EdgeInsets(top: 4, leading: 0, bottom: 4, trailing: 0))
        .listRowBackground(Color.clear)
    }

    private var searchingRow: some View {
        HStack(spacing: 10) {
            ProgressView()
            Text("Looking for Ruo servers…")
                .font(.subheadline)
                .foregroundStyle(.secondary)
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
            Text("Ruo Go and ruo start must be on the same Wi-Fi.")
        }
    }

    private func openPendingScan() {
        guard let code = pendingScan else { return }
        pendingScan = nil
        open(code)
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
                ProjectIcon(address: project.address)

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

/// A dev server found on the network: open it.
private struct ServerRow: View {
    let server: DiscoveredServer

    var body: some View {
        HStack(spacing: 12) {
            ProjectIcon(address: server.address)

            VStack(alignment: .leading, spacing: 2) {
                Text(server.name)
                    .font(.body)
                    .foregroundStyle(.primary)
                    .lineLimit(1)
                Text(server.address)
                    .font(.system(.caption, design: .monospaced))
                    .foregroundStyle(.secondary)
                    .lineLimit(1)
                    .truncationMode(.middle)
            }

            Spacer(minLength: 8)

            Image(systemName: "chevron.right")
                .font(.footnote.weight(.semibold))
                .foregroundStyle(.tertiary)
        }
        .contentShape(Rectangle())
    }
}
