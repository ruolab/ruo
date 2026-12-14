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

    /// Extracts the synced project, runs it natively and keeps it in sync
    /// with the dev server.
    ///
    /// Returns the error to show, or nil when the native app started.
    static func runProject(zip: URL, into directory: URL, server: URL) -> String? {
        let log = directory.deletingLastPathComponent().appendingPathComponent("ruo-native.log")
        try? FileManager.default.removeItem(at: log)
        let started = run(project(
            zip: pythonLiteral(zip.path),
            directory: pythonLiteral(directory.path),
            log: pythonLiteral(log.path),
            server: pythonLiteral(server.absoluteString)
        ))
        guard !started else { return nil }
        return (try? String(contentsOf: log, encoding: .utf8)) ?? "The native runtime failed."
    }

    /// *text* as a Python string literal.
    private static func pythonLiteral(_ text: String) -> String {
        "'" + text.replacingOccurrences(of: "\\", with: "\\\\").replacingOccurrences(of: "'", with: "\\'") + "'"
    }

    private static func project(zip: String, directory: String, log: String, server: String) -> String {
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
            import io
            import toga
            from rubicon.objc import NSObject, ObjCClass, SEL, objc_method
            from toga.style import Pack

            from ruo import Element, Root
            from ruo.layout import Size
            from ruo_toga import TogaBackend, _purgeModules

            def resolve(value):
                return value if isinstance(value, Element) else value()

            entry = None
            for name in ("main.py", "app.py"):
                if os.path.isfile(os.path.join(PROJECT, name)):
                    entry = name[:-3]
                    break

            if entry is not None:

                def build():
                    module = importlib.import_module(entry)
                    value = getattr(module, "app", None)
                    if value is None:
                        raise RuntimeError(entry + ".py has no app")
                    return value
            else:
                from ruo.element import el
                from ruo_router import Router, RouterView, scanApp

                appdir = os.path.join(PROJECT, "src", "app")
                if not os.path.isdir(appdir):
                    appdir = os.path.join(PROJECT, "app")
                if not os.path.isdir(appdir):
                    raise RuntimeError("no entry: main.py/app.py with app, or app/ routes")
                scanned = scanApp(appdir)
                router = Router(scanned.routes, notFound=scanned.notfound, errors=scanned.errors)

                def build():
                    scanned = scanApp(appdir)
                    router.routes = scanned.routes
                    router.notFound = scanned.notfound
                    router.errors = scanned.errors
                    return el(RouterView, router=router)

            backend = TogaBackend()
            windows = {}
            state = {}

            def close():
                windows["toga"].hidden = True
                windows["previous"].makeKeyAndVisible()

            def startup(app, **kwargs):
                container = toga.Box(style=Pack(direction="column", flex=1))
                root = Root(backend, container, size=Size(390, 844))
                root.render(resolve(build()))
                state["root"] = root
                return container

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

            # Hot reload: poll the dev server with If-None-Match, re-sync when
            # the sources change, purge the project modules and reconcile in
            # the same Root.
            import urllib.request

            SOURCE = \(server)
            NSTimer = ObjCClass("NSTimer")

            class Watcher(NSObject):
                @objc_method
                def check_(self, timer):
                    try:
                        request = urllib.request.Request(SOURCE, method="HEAD")
                        with urllib.request.urlopen(request, timeout=2) as response:
                            tag = response.headers.get("ETag")
                        if "tag" not in state:
                            state["tag"] = tag
                            return
                        if tag is None or tag == state["tag"]:
                            return
                        state["tag"] = tag
                        with urllib.request.urlopen(SOURCE, timeout=5) as response:
                            payload = response.read()
                        zipfile.ZipFile(io.BytesIO(payload)).extractall(PROJECT)
                        _purgeModules(PROJECT)
                        importlib.invalidate_caches()
                        state["root"].render(resolve(build()))
                    except BaseException:
                        import traceback

                        open(LOG, "a").write(traceback.format_exc())

            NSTimer.scheduledTimerWithTimeInterval_target_selector_userInfo_repeats_(
                1.0, Watcher(), SEL("check:"), None, True
            )
        except BaseException:
            import traceback

            open(LOG, "w").write(traceback.format_exc())
            raise
        """
    }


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
