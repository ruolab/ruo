import Foundation
import Python

/// CPython embedded in the app (architecture B of
/// `docs/architecture/ios-native-runtime.md`).
enum PythonRuntime {
    /// The interpreter's version, or why it did not start.
    static let version: String = start()

    /// Runs *code* in the embedded interpreter; logs the Python error on
    /// failure instead of bringing the app down.
    @discardableResult
    static func run(_ code: String) -> Bool {
        _ = version
        if PyRun_SimpleString(code) != 0 {
            PyErr_Print()
            return false
        }
        return true
    }

    /// Shows a small Ruo app rendered by Toga in its own window, over Ruo Go.
    ///
    /// Toga's iOS bootstrap normally owns `UIApplicationMain`; here the
    /// SwiftUI app already runs it, so the window is created and shown
    /// directly, and a Toga button hides it again.
    static func showNativeApp() {
        run(nativeApp)
    }

    /// Extracts the synced project and runs it natively.
    ///
    /// Returns the error to show, or nil when the native app started.
    static func runProject(zip: URL, into directory: URL) -> String? {
        let log = directory.deletingLastPathComponent().appendingPathComponent("ruo-native.log")
        try? FileManager.default.removeItem(at: log)
        let started = run(project(zip: pythonLiteral(zip.path), directory: pythonLiteral(directory.path), log: pythonLiteral(log.path)))
        guard !started else { return nil }
        return (try? String(contentsOf: log, encoding: .utf8)) ?? "The native runtime failed."
    }

    /// *text* as a Python string literal.
    private static func pythonLiteral(_ text: String) -> String {
        "'" + text.replacingOccurrences(of: "\\", with: "\\\\").replacingOccurrences(of: "'", with: "\\'") + "'"
    }

    private static func project(zip: String, directory: String, log: String) -> String {
        """
        import os, sys, shutil, zipfile
        PROJECT = \(directory)
        LOG = \(log)
        try:
            shutil.rmtree(PROJECT, ignore_errors=True)
            zipfile.ZipFile(\(zip)).extractall(PROJECT)
            os.chdir(PROJECT)
            for entry in (os.path.join(PROJECT, "src"), PROJECT):
                if os.path.isdir(entry) and entry not in sys.path:
                    sys.path.insert(0, entry)

            # Project files may hold JSX: the same import hook as ruo start.
            from ruo_lang.import_hook import install

            install([PROJECT])

            import importlib
            import toga
            from rubicon.objc import ObjCClass
            from toga.style import Pack

            from ruo import Element, Root
            from ruo.layout import Size
            from ruo_toga import TogaBackend

            element = None
            for name in ("main.py", "app.py"):
                if os.path.isfile(os.path.join(PROJECT, name)):
                    module = importlib.import_module(name[:-3])
                    element = getattr(module, "app", None)
                    if element is not None:
                        break
            if element is None:
                from ruo.element import el
                from ruo_router import Router, RouterView, scanApp

                appdir = os.path.join(PROJECT, "src", "app")
                if not os.path.isdir(appdir):
                    appdir = os.path.join(PROJECT, "app")
                if not os.path.isdir(appdir):
                    raise RuntimeError("no entry: main.py/app.py with app, or app/ routes")
                scanned = scanApp(appdir)
                router = Router(scanned.routes, notFound=scanned.notfound, errors=scanned.errors)
                element = el(RouterView, router=router)

            backend = TogaBackend()
            windows = {}

            def close():
                windows["toga"].hidden = True
                windows["previous"].makeKeyAndVisible()

            def startup(app, **kwargs):
                window = app.main_window
                container = toga.Box(style=Pack(direction="column", flex=1))
                root = Root(backend, container, size=Size(390, 844))
                root.render(element if isinstance(element, Element) else element())
                window.content = container

            app = toga.App(formal_name="Ruo", app_id="org.ruolab.ruo", startup=startup)
            app._impl.create()

            UIApplication = ObjCClass("UIApplication")
            previous = UIApplication.sharedApplication.keyWindow
            if previous is None:
                previous = UIApplication.sharedApplication.windows.firstObject
            toga_window = app.current_window._impl.native
            windows["previous"] = previous
            windows["toga"] = toga_window
            toga_window.windowScene = previous.windowScene
            toga_window.makeKeyAndVisible()
        except BaseException:
            import traceback

            open(LOG, "w").write(traceback.format_exc())
            raise
        """
    }

    private static let nativeApp = """
        import toga
        from rubicon.objc import ObjCClass
        from toga.style import Pack

        from ruo import Button, Root, Text, View
        from ruo.layout import Size
        from ruo_toga import TogaBackend

        backend = TogaBackend()
        windows = {}

        def close():
            windows["toga"].hidden = True
            windows["previous"].makeKeyAndVisible()

        def startup(app, **kwargs):
            window = app.main_window
            container = toga.Box(style=Pack(direction="column", flex=1))
            root = Root(backend, container, size=Size(390, 844))
            root.render(
                View(
                    style={
                        "flex": 1,
                        "padding": 24,
                        "gap": 16,
                        "backgroundColor": "#F6F5FA",
                    },
                    children=[
                        Text(
                            "Ruo Go",
                            style={"fontSize": 32, "fontWeight": "bold", "color": "#161320"},
                        ),
                        Text(
                            "This screen is drawn by CPython and native Toga widgets on your iPhone.",
                            style={"fontSize": 15, "color": "#6E6880"},
                        ),
                        Button(
                            "Close",
                            onPress=close,
                            style={
                                "padding": 12,
                                "backgroundColor": "#0075FF",
                                "borderRadius": 8,
                                "color": "#FFFFFF",
                            },
                        ),
                    ],
                )
            )
            window.content = container

        app = toga.App(formal_name="Ruo", app_id="org.ruolab.ruo", startup=startup)
        app._impl.create()

        UIApplication = ObjCClass("UIApplication")
        previous = UIApplication.sharedApplication.keyWindow
        if previous is None:
            previous = UIApplication.sharedApplication.windows.firstObject
        toga_window = app.current_window._impl.native
        windows["previous"] = previous
        windows["toga"] = toga_window
        toga_window.windowScene = previous.windowScene
        toga_window.makeKeyAndVisible()
        """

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
