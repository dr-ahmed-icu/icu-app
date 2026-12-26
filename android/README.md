# Android shell

The drug guide as an APK: a WebView around the same web app, with the whole site copied
into `assets/www` at build time and served through WebViewAssetLoader on
`https://appassets.androidplatform.net`, so `fetch()`, the relative `data/*.json` paths
and `localStorage` behave exactly as they do on the web and no network is needed.

- `gradle -p android assembleDebug` — installable debug APK (suffix `.debug`).
- `gradle -p android assembleRelease` — signed release, when `ANDROID_KEYSTORE_PATH`,
  `ANDROID_KEYSTORE_PASSWORD`, `ANDROID_KEY_ALIAS` and `ANDROID_KEY_PASSWORD` are set.
  CI reads them from the repository secrets; the keystore is never committed.

Version name is the web build id from `version.json`; version code is the commit count.

<!-- rebuilt for build 95f1281fbad4 -->

<!-- APK rebuilt for build 68ab42f29575 -->

<!-- build 01b28e47fef0: the APK now packs img/ and coverage.json too, rebuilds on every
     push to main, and asks in-app when the site has a newer build. -->
