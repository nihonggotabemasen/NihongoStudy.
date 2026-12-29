NIHONGO STUDY - ANDROID PROJECT

STATUS
- Ini adalah proyek Android WebView, belum berupa file APK.
- Aplikasi membuka materi HTML lokal dari dalam APK, jadi konten dapat dipakai tanpa internet.
- Tidak meminta izin mikrofon dan tidak memiliki fitur percakapan suara.
- Progres belajar disimpan secara lokal di perangkat melalui penyimpanan browser WebView.

BUILD APK MELALUI GITHUB ACTIONS (tanpa memasang Android Studio di PC)
1. Buat repository GitHub baru, misalnya NihongoStudyAndroid.
2. Upload seluruh isi folder proyek ini ke repository (termasuk folder .github).
3. Buka tab Actions dan pilih workflow "Build Nihongo Study APK".
4. Klik Run workflow.
5. Setelah proses selesai, buka hasil run dan unduh artifact "NihongoStudy-debug-apk".
6. Ekstrak ZIP artifact, lalu ambil app-debug.apk dan kirim ke HP Android.
7. Di HP, izinkan instalasi dari sumber yang digunakan jika diminta, lalu instal APK.

BUILD LOKAL
- Buka folder ini melalui Android Studio versi baru.
- Pastikan Android SDK Platform 35 dan JDK 17 tersedia.
- Jalankan Build > Build Bundle(s) / APK(s) > Build APK(s).

CATATAN MATERI
Versi HTML asal berisi materi contoh yang terbatas (sekitar 20 kosakata, 5 kanji, dan 5 pola grammar). Database 5.300+ kosakata dan grammar N5-N1 belum tersedia dalam sumber ini, jadi jangan menganggap jumlah materi tersebut sudah terpenuhi. Dataset perlu ditambahkan dan diverifikasi sebelum rilis materi lengkap.
