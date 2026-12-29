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

## Rebuilding after a content change

The APK carries the site inside it, so a content update reaches his phone only through a
new APK. `.github/workflows/android.yml` builds on any push that touches `android/**`
(changing the trigger to "every push" needs a token with the `workflow` scope, which the
deploy token does not have). So a content push should carry a one-line touch here:

    printf '\n<!-- rebuilt for %s -->\n' "$(cat version.json)" >> android/README.md
    git add android/README.md && git commit -m "android: rebuild for the new content build" && git push

That produces a release tagged `apk-<web build id>`, and the app itself offers the update
when it next launches (at most once a week) by comparing its own versionName with the
newest release tag.

<!-- rebuilt for web build {"version":"2c7dee572673","builtAt":"2026-12-26T15:18:13Z"} -->

<!-- rebuilt for {"version":"0dc65c615321","builtAt":"2026-12-27T05:45:05Z"} -->

<!-- rebuilt for {"version":"e5b1f453b22b","builtAt":"2026-12-27T18:38:40Z"} -->

<!-- rebuilt for {"version":"e6248bba4c2a","builtAt":"2026-12-27T18:42:00Z"} -->

<!-- rebuilt for {"version":"98caba1e5b1e","builtAt":"2026-12-27T19:35:18Z"} -->

<!-- rebuilt for {"version":"aef6bf19b615","builtAt":"2026-12-27T20:02:05Z"} -->

Build 3e4f92a37fb1: 29 dose cards (28 phase-1 drugs plus metamizole), chart screen, trade-name route fix.

Build 5bb5ba0b5437: Ringer's, isoprenaline and chlorpromazine pages; automatic offline download.

Build 6cfda74d1779: 441 dose cards.

<!-- apk rebuild for f8b02b602334 -->

<!-- apk rebuild for f73638079f13 -->
