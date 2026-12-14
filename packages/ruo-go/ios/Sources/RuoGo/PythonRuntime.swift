import Foundation
import Python

/// CPython embedded in the app (architecture B of
/// `docs/architecture/ios-native-runtime.md`).
enum PythonRuntime {
    /// The interpreter's version, or why it did not start.
    static let version: String = start()

    private static func start() -> String {
        var pre = PyPreConfig()
        PyPreConfig_InitPythonConfig(&pre)
        pre.utf8_mode = 1
        Py_PreInitialize(&pre)

        var config = PyConfig()
        PyConfig_InitPythonConfig(&config)
        defer { PyConfig_Clear(&config) }

        // The stdlib is bundled inside the embedded Python.framework.
        // (A local copy of the field avoids overlapping inout accesses.)
        if let frameworks = Bundle.main.privateFrameworksURL {
            let home = frameworks.appendingPathComponent("Python.framework/python").path
            var homeField = config.home
            home.withCString { _ = PyConfig_SetBytesString(&config, &homeField, $0) }
            config.home = homeField
        }
        config.buffered_stdio = 0
        config.write_bytecode = 0
        config.install_signal_handlers = 1

        let status = Py_InitializeFromConfig(&config)
        if PyStatus_Exception(status) != 0 {
            let reason = status.err_msg.map { String(cString: $0) } ?? "unknown error"
            NSLog("[RuoGo] Python did not start: %@", reason)
            return "unavailable"
        }
        let banner = String(cString: Py_GetVersion())
        NSLog("[RuoGo] Python %@", banner)
        return banner.split(separator: " ").first.map(String.init) ?? banner
    }
}
