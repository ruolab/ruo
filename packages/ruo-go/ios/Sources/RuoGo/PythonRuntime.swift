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
        // Without an interpreter there is no GIL to take.
        guard version != "unavailable" else { return false }
        // The main thread only holds the GIL while it runs Python: the
        // project's threads (timers, hot reload, async work) need it too.
        let gil = PyGILState_Ensure()
        defer { PyGILState_Release(gil) }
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
    static func runProject(
        zip: URL, into directory: URL, server: URL, tag: String, logEndpoint: URL
    ) -> String? {
        let log = directory.deletingLastPathComponent().appendingPathComponent("ruo-native.log")
        try? FileManager.default.removeItem(at: log)
        let started = run(project(
            zip: pythonLiteral(zip.path),
            directory: pythonLiteral(directory.path),
            log: pythonLiteral(log.path),
            server: pythonLiteral(server.absoluteString),
            tag: pythonLiteral(tag),
            logEndpoint: pythonLiteral(logEndpoint.absoluteString)
        ))
        guard !started else { return nil }
        return (try? String(contentsOf: log, encoding: .utf8)) ?? "The native runtime failed."
    }

    /// *text* as a Python string literal.
    private static func pythonLiteral(_ text: String) -> String {
        "'" + text.replacingOccurrences(of: "\\", with: "\\\\").replacingOccurrences(of: "'", with: "\\'") + "'"
    }

    private static func project(
        zip: String, directory: String, log: String, server: String, tag: String, logEndpoint: String
    ) -> String {
        """
        import os, sys, shutil, zipfile
        import urllib.request
        from pathlib import Path

        PROJECT = \(directory)
        LOG = \(log)
        SOURCE = \(server)
        TAG = \(tag)
        LOG_ENDPOINT = \(logEndpoint)
        state = globals().setdefault("_ruo_go_state", {})
        # Re-opening a project: the previous one stops syncing first.
        if state.get("sync") is not None:
            state.pop("sync").stop()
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
            from rubicon.objc import ObjCClass
            from rubicon.objc.eventloop import iOSLifecycle
            from toga.style import Pack

            from ruo import Element, Root
            from ruo.layout import Size
            from ruo_toga import TogaBackend
            from ruo_toga.sync import mainThreadPost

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
            # UIKit already runs the main run loop: attach asyncio to it once,
            # as toga's own main_loop does on iOS (iOSLifecycle starts nothing).
            loop = state.get("loop")
            if loop is None:
                loop = app._impl.loop
                loop.run_forever_cooperatively(lifecycle=iOSLifecycle())
                state["loop"] = loop
            # Timers, async components and springs run on the UI thread.
            state["root"].post = mainThreadPost(loop)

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

        # Hot reload: a failure here must not hide the app that just started.
        try:
            from ruo_toga.sync import SourceSync

            def report(text):
                # The phone has no console: errors go to the ruo start terminal.
                try:
                    request = urllib.request.Request(
                        LOG_ENDPOINT, data=text.encode("utf-8")[:100_000], method="POST"
                    )
                    urllib.request.urlopen(request, timeout=2).close()
                except Exception:
                    with open(LOG, "a") as file:
                        file.write(text[:100_000] + "\\n")

            sync = SourceSync(SOURCE, Path(PROJECT), tag=TAG)
            state["sync"] = sync
            sync.start(
                state["root"].post,
                lambda: state["root"].render(resolve(build())),
                report,
            )
        except BaseException:
            import traceback

            open(LOG, "a").write(traceback.format_exc())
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
        // Release the GIL taken by the initialization: run() takes it back.
        _ = PyEval_SaveThread()
        NSLog("[RuoGo] Python %@", banner)
        return banner.split(separator: " ").first.map(String.init) ?? banner
    }
}
