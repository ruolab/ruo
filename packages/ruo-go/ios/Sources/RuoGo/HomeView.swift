import SwiftUI

/// The Home tab: dev servers found on the network, recently opened projects,
/// and the QR scanner. Expo Go's home, for Ruo.
struct HomeView: View {
    let recent: [RecentProject]
    let open: (String) -> Void
    let remove: (RecentProject) -> Void
    let clearRecent: () -> Void

    @StateObject private var discovery = ServerDiscovery()
    @State private var showingURLInput = false
    @State private var showingHelp = false
    @State private var showingAccount = false
    @State private var urlText = ""
    @State private var scanning = false
    @State private var pendingScan: String?

    var body: some View {
        NavigationStack {
            ScrollView {
                VStack(spacing: 20) {
                    devServersSection
                    if !recent.isEmpty {
                        recentlyOpenedSection
                    }
                }
                .maxContentWidth()
                .padding()
            }
            .background(Color.systemBackground)
            .refreshable { await discovery.search() }
            .task { await discovery.search() }
            .navigationTitle("Home")
            .toolbar {
                ToolbarItem(placement: .navigationBarTrailing) {
                    Button {
                        showingURLInput = true
                    } label: {
                        Image(systemName: "plus")
                    }
                    .accessibilityLabel("Enter URL")
                }
                ToolbarItem(placement: .navigationBarTrailing) {
                    Button {
                        showingAccount = true
                    } label: {
                        Image(systemName: "person.crop.circle")
                            .font(.title3)
                    }
                    .accessibilityLabel("Account")
                }
            }
            .sheet(isPresented: $showingAccount) {
                AccountSheet()
            }
            .alert("Add project by URL", isPresented: $showingURLInput) {
                TextField("ruo://192.168.1.1:8000", text: $urlText)
                    .textInputAutocapitalization(.never)
                    .autocorrectionDisabled()
                    .keyboardType(.URL)
                Button("Cancel", role: .cancel) { urlText = "" }
                Button("Connect", action: connectURL)
                    .keyboardShortcut(.defaultAction)
                    .disabled(ruoWebURL(from: urlText) == nil)
            } message: {
                Text("Enter the URL of your development server or project.")
            }
            .alert("Troubleshooting", isPresented: $showingHelp) {
                Button("OK", role: .cancel) {}
            } message: {
                Text("Make sure Ruo Go and ruo start are on the same Wi-Fi, that the server is running, and that the address matches the one printed in the terminal. The QR code carries a one-time token: if it expired, restart ruo start to print a new one. Pull to refresh.")
            }
            .sheet(isPresented: $scanning, onDismiss: openPendingScan) {
                ScannerSheet { code in
                    pendingScan = code
                    scanning = false
                }
            }
        }
    }

    private var devServersSection: some View {
        VStack(alignment: .leading, spacing: 12) {
            HStack {
                Text("development servers")
                    .sectionHeaderStyle()
                Spacer()
                Button {
                    showingHelp = true
                } label: {
                    Text("help")
                        .font(.system(size: 12))
                }
            }

            if discovery.servers.isEmpty {
                if discovery.searching {
                    searchingCard
                } else {
                    instructionsCard
                }
            } else {
                VStack(spacing: 6) {
                    ForEach(discovery.servers) { server in
                        DevServerRow(server: server) { open(server.address) }
                    }
                }
            }

            Text("•  •  •")
                .font(.caption)
                .foregroundStyle(.secondary)
                .frame(maxWidth: .infinity)
                .padding(.vertical, 4)

            scanCard
            nativeCard
        }
    }

    private var searchingCard: some View {
        HStack(spacing: 10) {
            ProgressView()
            Text("Looking for servers…")
                .font(.subheadline)
                .foregroundStyle(.secondary)
        }
        .padding()
        .frame(maxWidth: .infinity, alignment: .leading)
        .background(Color.secondarySystemBackground)
        .clipShape(RoundedRectangle(cornerRadius: Design.Radius.large))
    }

    private var instructionsCard: some View {
        VStack(alignment: .leading, spacing: 12) {
            Text("Start a local development server with:")
                .font(.body)
            Text("ruo start")
                .font(.system(.callout, design: .monospaced))
                .padding(.horizontal, 12)
                .padding(.vertical, 10)
                .frame(maxWidth: .infinity, alignment: .leading)
                .background(Color.systemBackground)
                .clipShape(RoundedRectangle(cornerRadius: Design.Radius.medium))
            Text("Select the local server when it appears here.")
                .font(.subheadline)
                .foregroundStyle(.secondary)
        }
        .padding()
        .frame(maxWidth: .infinity, alignment: .leading)
        .background(Color.secondarySystemBackground)
        .clipShape(RoundedRectangle(cornerRadius: Design.Radius.large))
    }

    private var scanCard: some View {
        Button {
            scanning = true
        } label: {
            HStack(spacing: 12) {
                Image(systemName: "qrcode.viewfinder")
                    .font(.system(size: 18))
                    .foregroundStyle(.white)
                    .frame(width: 40, height: 40)
                    .background(
                        Color(uiColor: .darkGray),
                        in: RoundedRectangle(cornerRadius: Design.Radius.medium)
                    )
                VStack(alignment: .leading, spacing: 2) {
                    Text("Scan QR Code")
                        .font(.body)
                        .fontWeight(.semibold)
                        .foregroundStyle(.primary)
                    Text("Open a project from the terminal")
                        .font(.caption)
                        .foregroundStyle(.secondary)
                }
                Spacer()
                Image(systemName: "chevron.right")
                    .font(.caption)
                    .foregroundStyle(.secondary)
            }
            .padding()
            .background(Color.secondarySystemBackground)
            .clipShape(RoundedRectangle(cornerRadius: Design.Radius.large))
        }
        .buttonStyle(.plain)
    }

    private var nativeCard: some View {
        Button {
            PythonRuntime.showNativeApp()
        } label: {
            HStack(spacing: 12) {
                Image(systemName: "chevron.left.forwardslash.chevron.right")
                    .font(.system(size: 18))
                    .foregroundStyle(.white)
                    .frame(width: 40, height: 40)
                    .background(
                        Color(uiColor: .darkGray),
                        in: RoundedRectangle(cornerRadius: Design.Radius.medium)
                    )
                VStack(alignment: .leading, spacing: 2) {
                    Text("Native Python Demo")
                        .font(.body)
                        .fontWeight(.semibold)
                        .foregroundStyle(.primary)
                    Text("Ruo rendered by Toga on the phone")
                        .font(.caption)
                        .foregroundStyle(.secondary)
                }
                Spacer()
                Image(systemName: "chevron.right")
                    .font(.caption)
                    .foregroundStyle(.secondary)
            }
            .padding()
            .background(Color.secondarySystemBackground)
            .clipShape(RoundedRectangle(cornerRadius: Design.Radius.large))
        }
        .buttonStyle(.plain)
    }

    private var recentlyOpenedSection: some View {        VStack(alignment: .leading, spacing: 0) {
            HStack {
                Text("recently opened")
                    .sectionHeaderStyle()
                Spacer()
                Button("clear".uppercased()) { clearRecent() }
                    .font(.system(size: 12))
            }

            VStack(spacing: 6) {
                ForEach(recent) { project in
                    RecentlyOpenedRow(project: project) { open(project.address) }
                        .contextMenu {
                            Button(role: .destructive) {
                                remove(project)
                            } label: {
                                Label("Remove", systemImage: "trash")
                            }
                        }
                }
            }
            .padding(.top)
        }
    }

    private func connectURL() {
        let text = urlText.trimmingCharacters(in: .whitespacesAndNewlines)
        guard ruoWebURL(from: text) != nil else { return }
        urlText = ""
        Haptics.success()
        open(text)
    }

    private func openPendingScan() {
        guard let code = pendingScan else { return }
        pendingScan = nil
        open(code)
    }
}

private struct DevServerRow: View {
    let server: DiscoveredServer
    let action: () -> Void

    var body: some View {
        Button(action: action) {
            HStack(spacing: 12) {
                ProjectIcon(address: server.address, size: 40)
                VStack(alignment: .leading, spacing: 2) {
                    Text(server.name)
                        .font(.body)
                        .fontWeight(.semibold)
                        .foregroundStyle(.primary)
                        .lineLimit(1)
                    Text(server.address)
                        .font(.caption)
                        .foregroundStyle(.secondary)
                        .lineLimit(1)
                        .truncationMode(.middle)
                }
                Spacer(minLength: 8)
                Image(systemName: "chevron.right")
                    .font(.caption)
                    .foregroundStyle(.secondary)
            }
            .padding()
            .background(Color.secondarySystemBackground)
            .clipShape(RoundedRectangle(cornerRadius: Design.Radius.large))
        }
        .buttonStyle(.plain)
    }
}

private struct RecentlyOpenedRow: View {
    let project: RecentProject
    let action: () -> Void

    var body: some View {
        Button(action: action) {
            HStack(spacing: 12) {
                ProjectIcon(address: project.address, size: 40)
                VStack(alignment: .leading, spacing: 2) {
                    Text(host)
                        .font(.body)
                        .fontWeight(.semibold)
                        .foregroundStyle(.primary)
                        .lineLimit(1)
                    Text(project.address)
                        .font(.caption)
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
            .padding()
            .background(Color.secondarySystemBackground)
            .clipShape(RoundedRectangle(cornerRadius: Design.Radius.large))
        }
        .buttonStyle(.plain)
    }

    private var host: String {
        URLComponents(string: project.address)?.host ?? project.address
    }
}
