package dev.ruo.go

import android.annotation.SuppressLint
import android.app.Activity
import android.content.Intent
import android.os.Bundle
import android.webkit.WebView
import android.webkit.WebViewClient

/**
 * Ruo Go development client: shows the Ruo app served by `ruo start` in a
 * WebView.
 *
 * This is a development convenience, not the native rendering path: the Ruo
 * core renders natively through host backends, and the native mobile renderer
 * lives in `ruo_skia.uikit` (iOS/UIKit today). An Android native host would
 * embed CPython and paint the same Skia session.
 *
 * The address comes from a `ruo://host:port` intent (QR code / adb) and falls
 * back to the emulator loopback `http://10.0.2.2:8000`, where the dev server
 * is reachable from an Android emulator.
 */
class MainActivity : Activity() {
    private lateinit var webView: WebView

    @SuppressLint("SetJavaScriptEnabled")
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        webView = WebView(this).apply {
            settings.javaScriptEnabled = true
            settings.domStorageEnabled = true
            webViewClient = WebViewClient()
        }
        setContentView(webView)
        webView.loadUrl(address(intent))
    }

    override fun onNewIntent(intent: Intent) {
        super.onNewIntent(intent)
        webView.loadUrl(address(intent))
    }

    /** The Ruo address: `ruo://host:port` intent, else the emulator loopback. */
    private fun address(intent: Intent?): String {
        val uri = intent?.data
        if (uri != null && uri.scheme == "ruo") {
            val port = if (uri.port > 0) uri.port else 8000
            return "http://${uri.host}:$port"
        }
        return "http://10.0.2.2:8000"
    }
}
