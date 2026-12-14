import SwiftUI

/// The Learn tab: the shortest path from a project on disk to the app.
struct LearnView: View {
    var body: some View {
        NavigationStack {
            ScrollView {
                VStack(alignment: .leading, spacing: 16) {
                    Text("Learn the basics with bite-sized steps.")
                        .foregroundStyle(.secondary)

                    LazyVStack(spacing: 8) {
                        LessonRow(
                            number: 1,
                            title: "Start your dev server",
                            detail: "In your project folder on the computer:",
                            command: "ruo start"
                        )
                        LessonRow(
                            number: 2,
                            title: "Open Ruo Go",
                            detail: "Scan the terminal QR code, or add the URL from Home."
                        )
                        LessonRow(
                            number: 3,
                            title: "Share the Wi-Fi",
                            detail: "The iPhone and the computer must be on the same network."
                        )
                    }

                    Spacer(minLength: 0)
                }
                .maxContentWidth()
                .padding()
            }
            .background(Color.systemBackground)
            .navigationTitle("Learn")
        }
    }
}

private struct LessonRow: View {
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
                    .foregroundStyle(.primary)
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

            Spacer(minLength: 0)
        }
        .padding()
        .frame(maxWidth: .infinity, alignment: .leading)
        .background(Color.secondarySystemBackground)
        .clipShape(RoundedRectangle(cornerRadius: Design.Radius.large))
    }
}
