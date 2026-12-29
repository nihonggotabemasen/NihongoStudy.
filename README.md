# Nihongo Study Offline — Android project (alpha)

This is an Android Studio project wrapping the existing Nihongo Study HTML app in a local WebView. It requires no internet permission and has no microphone/audio features. Learning progress is stored locally with browser localStorage.

## Build APK
1. Open this folder in Android Studio (Hedgehog or newer).
2. Allow Gradle sync and install Android SDK Platform 35 if prompted.
3. Select **Build > Build Bundle(s) / APK(s) > Build APK(s)**.
4. Android Studio writes the APK under `app/build/outputs/apk/debug/`.

## Important content status
This is an **alpha shell**, not the requested final 5,300+ vocabulary release. The included HTML retains the prior project and a small starter set for N5–N1, with a search field, flashcards, kanji, grammar sample, quiz and local progress. It does not yet contain 5,300 vocabulary entries, 2,383 kanji, or 526 grammar records. Those need to be imported from a complete licensed dataset and translated/reviewed into Indonesian before calling the content complete.

Recommended upstream dataset: OpenJLPT (CC BY-SA 4.0), which documents 7,811 vocabulary entries, 2,383 kanji and 526 grammar points. Its JLPT level assignment is community-derived because JLPT no longer publishes official vocabulary/kanji/grammar lists. Keep the required attribution and share-alike terms when redistributing adapted data.

Project source: https://github.com/evanclan/OpenJLPT
License details: https://github.com/evanclan/OpenJLPT/blob/main/LICENSE


## Expanded offline vocabulary database

The GitHub Actions workflow downloads the OpenJLPT N5–N1 vocabulary data at build time and bundles it into `app/src/main/assets/vocab-data.js`. The resulting APK works offline and includes approximately 7,800 words. English source glosses are retained; Indonesian glosses are generated during the build when the Argos Translate en→id model is available. Check `vocab-build-report.json` in the Actions artifact for the exact counts and translation coverage.

Dataset attribution and license: see `OPENJLPT-NOTICE.md` (CC BY-SA 4.0). JLPT levels are community estimates, not official current lists.
