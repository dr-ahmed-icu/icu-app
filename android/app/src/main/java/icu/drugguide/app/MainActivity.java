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
 * through a new APK. The published version.json is checked once per launch, and when
 * the site has moved on the app offers the download instead of going stale silently.
 */
public class MainActivity extends Activity {

    private static final String VERSION_URL =
            "https://dr-ahmed-icu.github.io/icu-app/version.json";
    private static final String APK_URL =
            "https://github.com/dr-ahmed-icu/icu-app/releases/latest/download/drug-guide.apk";
    private static final String PREFS = "icu-app";
    private static final String ASKED = "asked-for-version";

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
        s.setSupportZoom(false);
        s.setMediaPlaybackRequiresUserGesture(true);
        s.setTextZoom(100);

        web.setWebViewClient(new WebViewClientCompat() {
            @Override
            public WebResourceResponse shouldInterceptRequest(WebView view, WebResourceRequest request) {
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
     * Reads the published version.json in the background. Offline, slow or broken
     * responses are ignored: the app is complete on its own and never waits for this.
     */
    private void checkForUpdate() {
        final String installed = installedVersion();
        if (installed == null || installed.isEmpty()) return;

        new Thread(() -> {
            String published = null;
            HttpURLConnection c = null;
            try {
                c = (HttpURLConnection) new URL(VERSION_URL + "?t=" + System.currentTimeMillis())
                        .openConnection();
                c.setConnectTimeout(4000);
                c.setReadTimeout(4000);
                c.setUseCaches(false);
                ByteArrayOutputStream out = new ByteArrayOutputStream();
                InputStream in = c.getInputStream();
                byte[] buf = new byte[4096];
                int n;
                while ((n = in.read(buf)) > 0) out.write(buf, 0, n);
                in.close();
                published = new JSONObject(out.toString("UTF-8")).optString("version", "");
            } catch (Exception ignored) {
                // no network, or nothing usable: nothing to say
            } finally {
                if (c != null) c.disconnect();
            }
            if (published == null || published.isEmpty() || published.equals(installed)) return;
            offerUpdate(published);
        }, "update-check").start();
    }

    private void offerUpdate(final String published) {
        runOnUiThread(() -> {
            SharedPreferences prefs = getSharedPreferences(PREFS, MODE_PRIVATE);
            if (published.equals(prefs.getString(ASKED, ""))) return;
            if (isFinishing() || isDestroyed()) return;

            new AlertDialog.Builder(this)
                    .setTitle(R.string.update_title)
                    .setMessage(R.string.update_message)
                    .setPositiveButton(R.string.update_yes, (d, w) -> {
                        prefs.edit().putString(ASKED, published).apply();
                        openOutside(Uri.parse(APK_URL));
                    })
                    .setNegativeButton(R.string.update_later, (d, w) ->
                            prefs.edit().putString(ASKED, published).apply())
                    .show();
        });
    }

    @Override
    public void onBackPressed() {
        if (web != null && web.canGoBack()) web.goBack();
        else super.onBackPressed();
    }
}
