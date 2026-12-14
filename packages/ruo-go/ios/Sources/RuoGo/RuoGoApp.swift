import SwiftUI

@main
struct RuoGoApp: App {
    var body: some Scene {
        WindowGroup {
            ContentView()
                .tint(Design.blue)
                .onAppear { _ = PythonRuntime.version }
        }
    }
}
