package icu.drugguide.app;

import android.annotation.SuppressLint;
import android.app.Activity;
import android.app.AlertDialog;
import android.content.Intent;
import android.content.SharedPreferences;
import android.net.Uri;
import android.os.Bundle;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebSettings;
import android.webkit.WebView;

import androidx.webkit.WebViewAssetLoader;
import androidx.webkit.WebViewClientCompat;

import org.json.JSONObject;

import java.io.ByteArrayOutputStream;
import java.io.InputStream;
import java.net.HttpURLConnection;
import java.net.URL;

/**
 * The whole drug guide ships inside the APK. The page is served through
 * WebViewAssetLoader on https://appassets.androidplatform.net so that fetch(),
 * relative data/*.json paths and localStorage behave exactly as they do on the web,
 * with no network and no service worker needed.
 *
 * Because the site is inside the package, a content update only reaches the phone
 * through a new APK. The newest published release is checked once per launch, and when
 * it carries a build newer than this one the app offers the download, at most weekly,
 * instead of going stale without telling him.
 */
public class MainActivity extends Activity {

    /** The latest published APK, and the release that carries it. */
    private static final String RELEASE_API =
            "https://api.github.com/repos/dr-ahmed-icu/icu-app/releases/latest";
    private static final String APK_URL =
            "https://github.com/dr-ahmed-icu/icu-app/releases/latest/download/app-release.apk";
    private static final String PREFS = "icu-app";
    private static final String ASKED = "asked-for-version";
    private static final String ASKED_AT = "asked-at";
    /** A newer build can appear almost daily; asking more often than this would be noise. */
    private static final long ASK_EVERY_MS = 7L * 24 * 60 * 60 * 1000;

    private WebView web;

    @SuppressLint("SetJavaScriptEnabled")
    @Override
    protected void onCreate(Bundle state) {
        super.onCreate(state);

        final WebViewAssetLoader loader = new WebViewAssetLoader.Builder()
                .addPathHandler("/assets/", new WebViewAssetLoader.AssetsPathHandler(this))
                .build();

        web = new WebView(this);
        setContentView(web);

        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setDatabaseEnabled(true);
        s.setAllowFileAccess(false);
        s.setAllowContentAccess(false);
        s.setSupportZoom(true);
        s.setBuiltInZoomControls(true);
        s.setDisplayZoomControls(false);
        s.setMediaPlaybackRequiresUserGesture(true);
        s.setTextZoom(100);

        web.setWebViewClient(new WebViewClientCompat() {
            @Override
            public WebResourceResponse shouldInterceptRequest(WebView view, WebResourceRequest request) {
                String url = request.getUrl().toString();
                // This is already an installed app, so the site's two "install it" prompts have
                // nothing to do here and would only offer a button that does nothing: the home
                // banner (shown when the browser offers an install prompt) and the drawer row
                // (which the site hides itself once data-installed is set). Both are turned off
                // before the app boots. Anything unexpected falls back to the plain asset.
                if (url.endsWith("/assets/www/index.html") || url.endsWith("/assets/www/")) {
                    try {
                        java.io.InputStream in = getAssets().open("www/index.html");
                        java.io.ByteArrayOutputStream bo = new java.io.ByteArrayOutputStream();
                        byte[] buf = new byte[8192];
                        int n;
                        while ((n = in.read(buf)) > 0) bo.write(buf, 0, n);
                        in.close();
                        String html = bo.toString("UTF-8");
                        int head = html.indexOf("<head>");
                        if (head >= 0) {
                            String inject = "<style>.installbar{display:none!important}</style>"
                                    + "<script>try{document.documentElement.setAttribute"
                                    + "('data-installed','1');}catch(e){}</script>";
                            html = html.substring(0, head + 6) + inject + html.substring(head + 6);
                            WebResourceResponse r = new WebResourceResponse("text/html", "utf-8",
                                    new java.io.ByteArrayInputStream(html.getBytes("UTF-8")));
                            r.setStatusCodeAndReasonPhrase(200, "OK");
                            return r;
                        }
                    } catch (Exception ignored) {
                        // fall through to the asset itself
                    }
                }
                return loader.shouldInterceptRequest(request.getUrl());
            }

            @Override
            public void onPageStarted(WebView view, String url, android.graphics.Bitmap favicon) {
                // inside the package there is nothing to install: the service worker would
                // only fail on this origin, so stub its registration before the page runs
                view.evaluateJavascript(
                        "(function(){try{navigator.serviceWorker.register=function(){return Promise.resolve({});};}catch(e){}})();",
                        null);
            }

            @Override
            public boolean shouldOverrideUrlLoading(WebView view, WebResourceRequest request) {
                String u = request.getUrl().toString();
                if (u.startsWith("https://appassets.androidplatform.net/")) return false;
                // any outside link opens in the phone's browser instead of inside the app
                openOutside(request.getUrl());
                return true;
            }
        });

        web.loadUrl("https://appassets.androidplatform.net/assets/www/index.html");

        checkForUpdate();
    }

    private void openOutside(Uri uri) {
        try {
            startActivity(new Intent(Intent.ACTION_VIEW, uri));
        } catch (Exception ignored) {
        }
    }

    /** The version inside this package, which is the web build id it was packed from. */
    private String installedVersion() {
        try {
            return getPackageManager().getPackageInfo(getPackageName(), 0).versionName;
        } catch (Exception e) {
            return null;
        }
    }

    /**
     * Asks GitHub for the newest published APK and compares its release tag with the
     * build packed into this one. Offline, slow or broken responses are ignored: the app
     * is complete on its own and never waits for this.
     */
    private void checkForUpdate() {
        final String installed = installedVersion();
        if (installed == null || installed.isEmpty()) return;

        new Thread(() -> {
            String tag = null;
            HttpURLConnection c = null;
            try {
                c = (HttpURLConnection) new URL(RELEASE_API).openConnection();
                c.setConnectTimeout(4000);
                c.setReadTimeout(4000);
                c.setUseCaches(false);
                c.setRequestProperty("Accept", "application/vnd.github+json");
                ByteArrayOutputStream out = new ByteArrayOutputStream();
                InputStream in = c.getInputStream();
                byte[] buf = new byte[4096];
                int n;
                while ((n = in.read(buf)) > 0) out.write(buf, 0, n);
                in.close();
                tag = new JSONObject(out.toString("UTF-8")).optString("tag_name", "");
            } catch (Exception ignored) {
                // no network, or nothing usable: nothing to say
            } finally {
                if (c != null) c.disconnect();
            }
            // the release tag is apk-<web build id>, which is this app's versionName
            if (tag == null || tag.isEmpty() || tag.equals("apk-" + installed)) return;
            offerUpdate(tag);
        }, "update-check").start();
    }

    private void offerUpdate(final String tag) {
        runOnUiThread(() -> {
            SharedPreferences prefs = getSharedPreferences(PREFS, MODE_PRIVATE);
            long now = System.currentTimeMillis();
            if (now - prefs.getLong(ASKED_AT, 0L) < ASK_EVERY_MS) return;
            if (isFinishing() || isDestroyed()) return;

            new AlertDialog.Builder(this)
                    .setTitle(R.string.update_title)
                    .setMessage(R.string.update_message)
                    .setPositiveButton(R.string.update_yes, (d, w) -> {
                        prefs.edit().putString(ASKED, tag).putLong(ASKED_AT, now).apply();
                        openOutside(Uri.parse(APK_URL));
                    })
                    .setNegativeButton(R.string.update_later, (d, w) ->
                            prefs.edit().putString(ASKED, tag).putLong(ASKED_AT, now).apply())
                    .show();
        });
    }

    @Override
    public void onBackPressed() {
        if (web != null && web.canGoBack()) web.goBack();
        else super.onBackPressed();
    }
}
