import SwiftUI

/// The Ruo Go home: open a dev server by address or from the recent list.
///
/// The QR code printed by `ruo start` opens the app through the `ruo` URL
/// scheme, so scanning needs no screen here.
struct HomeView: View {
    @Binding var address: String
    let recent: [RecentProject]
    let open: (String) -> Void
    let remove: (RecentProject) -> Void

    var body: some View {
        NavigationStack {
            List {
                Section {
                    TextField("ruo://machine:port", text: $address)
                        .autocorrectionDisabled()
                        .textInputAutocapitalization(.never)
                        .keyboardType(.URL)
                        .onSubmit { open(address) }
                } header: {
                    Text("Development server")
                } footer: {
                    Text("Scan the QR code printed by `ruo start`, or enter its ruo:// address.")
                }

                Section("Recently opened") {
                    if recent.isEmpty {
                        Text("Nothing yet: an opened project shows up here.")
                            .foregroundStyle(.secondary)
                    }
                    ForEach(recent) { project in
                        Button {
                            open(project.address)
                        } label: {
                            VStack(alignment: .leading, spacing: 2) {
                                Text(project.address)
                                    .font(.callout)
                                    .lineLimit(1)
                                Text(project.openedAt, style: .relative)
                                    .font(.caption)
                                    .foregroundStyle(.secondary)
                            }
                        }
                        .tint(.primary)
                    }
                    .onDelete { offsets in
                        offsets.map { recent[$0] }.forEach(remove)
                    }
                }
            }
            .navigationTitle("Ruo Go")
        }
    }
}
