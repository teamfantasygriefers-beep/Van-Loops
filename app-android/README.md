# Loops for Android (test app)

A [Trusted Web Activity](https://developer.chrome.com/docs/android/trusted-web-activity/) that opens the Loops site full screen in Chrome. Because it is the site itself, accounts, alerts, push notifications and offline use all work the same as on the web, and every site update shows up in the app right away.

- **Build:** the `Android test app` workflow builds it on every change in this folder (or run it by hand) and attaches `loops-android-test.apk` to the **android-test** pre-release on GitHub.
- **Install:** open that release on an Android phone, tap the APK, and allow installs from the browser when asked.
- **Address bar:** until the site proves it owns the app (a `/.well-known/assetlinks.json` file at the root of the domain, which a GitHub project site can't serve), Chrome shows a thin address bar at the top. A custom domain or a `teamfantasygriefers-beep.github.io` user-site repo fixes that; the fingerprint to put in the file is in the release notes.
- **Google Play:** needs a Play developer account and its own upload key (not the test key).
