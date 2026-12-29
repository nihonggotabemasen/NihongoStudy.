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


## Status rilis dan batasan materi

- Aplikasi berjalan melalui Android WebView dan memuat aset lokal (`file:///android_asset/index.html`).
- Tidak ada izin INTERNET, mikrofon, atau akses jaringan yang diminta aplikasi.
- Progres disimpan lokal pada perangkat melalui browser storage WebView.
- Data kosakata/kanji/grammar di dalam aset saat ini masih data contoh untuk uji fungsi. Jangan menganggap jumlah target 7.811 kosakata, 2.383 kanji, dan 526 grammar sudah terpenuhi. Paket data lengkap harus dimasukkan, diperiksa duplikasi/arti/cara baca, dan diuji sebelum dinyatakan final.

## Build APK dengan GitHub Actions

1. Buat repository GitHub baru bernama `NihongoStudyAndroid`.
2. Upload seluruh isi folder proyek ini (bukan folder ZIP sebagai satu file) ke branch `main`.
3. Buka tab **Actions**, pilih **Build Nihongo Study APK**, lalu tekan **Run workflow**.
4. Setelah selesai, buka hasil workflow dan unduh artifact `NihongoStudy-debug-apk`.
5. Ekstrak ZIP artifact, lalu instal `app-debug.apk` pada Android. Untuk instalasi, Android mungkin meminta izin memasang aplikasi dari sumber tersebut.

Build membutuhkan koneksi internet di GitHub Actions untuk mengunduh Gradle dan Android Gradle Plugin. Setelah APK terpasang, materi lokal aplikasi dapat digunakan tanpa internet.
