import SwiftUI

/// The Learn tab: the shortest path from a project on disk to the app.
struct LearnView: View {
    var body: some View {
        NavigationStack {
            ScrollView {
                VStack(spacing: 20) {
                    VStack(alignment: .leading, spacing: 12) {
                        Text("getting started")
                            .sectionHeaderStyle()
                        Lesson(
                            number: 1,
                            title: "Start your dev server",
                            detail: "In your project folder on the computer:",
                            command: "ruo start"
                        )
                        Lesson(
                            number: 2,
                            title: "Open Ruo Go",
                            detail: "Scan the terminal QR code, or add the URL with the + button on Home."
                        )
                        Lesson(
                            number: 3,
                            title: "Stay on the same Wi-Fi",
                            detail: "The iPhone and the computer must share the network."
                        )
                    }

                    VStack(alignment: .leading, spacing: 12) {
                        Text("pairing")
                            .sectionHeaderStyle()
                        VStack(alignment: .leading, spacing: 8) {
                            Text("One-time token")
                                .font(.body)
                                .fontWeight(.semibold)
                            Text("The QR code carries a token Ruo Go redeems once. After that, the project stays in Recently Opened with its durable address.")
                                .font(.subheadline)
                                .foregroundStyle(.secondary)
                        }
                        .padding()
                        .frame(maxWidth: .infinity, alignment: .leading)
                        .background(Color.secondarySystemBackground)
                        .clipShape(RoundedRectangle(cornerRadius: Design.Radius.large))
                    }
                }
                .maxContentWidth()
                .padding()
            }
            .background(Color.systemBackground)
            .navigationTitle("Learn")
        }
    }
}

private struct Lesson: View {
    let number: Int
    let title: String
    let detail: String
    var command: String?

    var body: some View {
        HStack(alignment: .top, spacing: 12) {
            Text("\(number)")
                .font(.caption.weight(.bold))
                .foregroundStyle(.white)
                .frame(width: 22, height: 22)
                .background(Design.blue, in: Circle())

            VStack(alignment: .leading, spacing: 6) {
                Text(title)
                    .font(.body)
                    .fontWeight(.semibold)
                Text(detail)
                    .font(.subheadline)
                    .foregroundStyle(.secondary)
                if let command {
                    Text(command)
                        .font(.system(.callout, design: .monospaced))
                        .padding(.horizontal, 12)
                        .padding(.vertical, 8)
                        .frame(maxWidth: .infinity, alignment: .leading)
                        .background(Color.systemBackground)
                        .clipShape(RoundedRectangle(cornerRadius: Design.Radius.medium))
                }
            }
        }
        .padding()
        .frame(maxWidth: .infinity, alignment: .leading)
        .background(Color.secondarySystemBackground)
        .clipShape(RoundedRectangle(cornerRadius: Design.Radius.large))
    }
}
