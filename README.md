# FaHuSa Games v2.3

**Fa**timah • **Hu**sain • **Sa**tria — Belajar, bermain, bertumbuh.

PWA edukasi touchscreen usia 3–7 tahun. Delapan modul: angka, huruf, bentuk, pola, daya ingat, emosi, menjiplak, menggambar. Enam modul soal memiliki level adaptif berbasis jawaban; dua modul gambar tidak dinilai otomatis. Pemandu bisa dipilih atau mengikuti modul. Karakter bawaan adalah tiga karikatur realistis hasil generasi dari foto referensi keluarga, dengan latar transparan dan format WebP teroptimasi (384 × 512 piksel). Tidak ada foto asli dalam repo publik. Foto pribadi opsional dapat dipilih melalui Ruang orang tua dan tetap di penyimpanan browser.

## Karakter pemandu permainan

| Kak Fatimah | Bang Husain | Adik Satria |
| --- | --- | --- |
| ![Kak Fatimah](characters/fatimah.webp) | ![Bang Husain](characters/husain.webp) | ![Adik Satria](characters/satria.webp) |
| Kakak pertama | Abang kedua | Adik ketiga |

Karakter ditampilkan pada beranda dan selama permainan. Ketiga aset ikut dicache untuk mode offline. Pilihan foto lokal yang telah disimpan tetap dihormati; gunakan tombol kembali ke karikatur di ruang orang tua untuk memakai karakter bawaan.

## Cara menggunakan (Windows, Android dan iPhone)

- Windows: klik START-WINDOWS.cmd jika Python 3 terpasang, lalu buka http://localhost:8770/.
- GitHub Pages: Settings → Pages → Deploy from a branch → main → /(root) → Save. Setelah deployment sukses, alamat umumnya https://agusperdanawindarto.github.io/FaHuSa-Games/.
- Android: Chrome → Instal aplikasi/Tambahkan ke layar utama. iOS: Safari → Bagikan → Tambahkan ke Layar Utama. Tunggu cache offline siap.

### 1. Buka aplikasi
Unduh [ZIP branch main](https://github.com/agusperdanawindarto/FaHuSa-Games/archive/refs/heads/main.zip), ekstrak semua file, dan jalankan START-WINDOWS.cmd. Jendela server harus tetap terbuka. Jika Python belum tersedia, instal Python 3. Port localhost tetap 8770 agar riwayat tetap berada pada origin yang sama.

### 2. Pilih pemandu dan usia
Pada beranda pilih Kak Fatimah, Bang Husain, atau Adik Satria. Pilih kembali untuk mengaktifkan pemandu otomatis per modul. Tentukan usia 3–4, 5–6, atau 7 tahun.

### 3. Pilih permainan
| Permainan | Cara bermain |
| --- | --- |
| Dunia Angka | Hitung objek atau jawab operasi hitung. |
| Dunia Huruf | Cocokkan huruf, pilih huruf awal atau akhir kata. |
| Warna dan Bentuk | Pilih bentuk sesuai petunjuk. |
| Logika dan Puzzle | Lanjutkan pola bentuk. |
| Daya Ingat | Amati gambar, tekan Saya siap, jawab gambar atau posisi. |
| Mengenal Emosi | Cocokkan ekspresi atau situasi dengan kemungkinan perasaan. |
| Menjiplak Garis | Ikuti garis putus-putus dengan jari/mouse. |
| Studio Kreativitas | Pilih warna dan gambar bebas. |

### 4. Selesaikan sesi
Jawab dengan menyentuh pilihan; tekan Lanjut setelah jawaban benar. Sesi soal terdiri dari lima latihan. Pada modul gambar, buat gambar atau garis terlebih dahulu dan tekan Selesai. Tombol Dengarkan menggunakan suara Indonesia lokal jika tersedia.

### 5. Laporan orang tua
Tekan Orang tua untuk melihat latihan, jawaban mandiri, dan level per kelompok usia. Latihan menggambar tidak diberi nilai kecerdasan. Tiga jawaban mandiri berturut-turut menaikkan level; dua kesalahan dalam satu soal menurunkannya setelah soal selesai.

### 6. Instal dan offline
Aktifkan GitHub Pages terlebih dahulu untuk akses HP lewat HTTPS. Buka situs di browser HP, pilih Pasang aplikasi atau Tambahkan ke layar utama. Tunggu status Permainan siap offline. Tes dengan mode pesawat lalu buka kembali aplikasi. Jangan hapus data situs jika ingin mempertahankan riwayat.

## Screenshot dan pengujian
<!-- SCREENSHOTS:START -->
Screenshot aktual dari pengujian Chromium otomatis; data laporan merupakan data uji, bukan hasil anak.

#### 1. Beranda — pilih pemandu dan usia

![ 1. Beranda — pilih pemandu dan usia ](docs/screenshots/01-beranda.jpg)

#### 2. Dunia Angka

![ 2. Dunia Angka ](docs/screenshots/02-angka.jpg)

#### 3. Dunia Huruf

![ 3. Dunia Huruf ](docs/screenshots/03-huruf.jpg)

#### 4. Warna dan Bentuk

![ 4. Warna dan Bentuk ](docs/screenshots/04-bentuk.jpg)

#### 5. Logika dan Puzzle

![ 5. Logika dan Puzzle ](docs/screenshots/05-pola.jpg)

#### 6. Daya Ingat — amati gambar

![ 6. Daya Ingat — amati gambar ](docs/screenshots/06-daya-ingat-amati.jpg)

#### 7. Daya Ingat — jawab

![ 7. Daya Ingat — jawab ](docs/screenshots/06-memori.jpg)

#### 8. Mengenal Emosi

![ 8. Mengenal Emosi ](docs/screenshots/07-emosi.jpg)

#### 9. Menjiplak Garis

![ 9. Menjiplak Garis ](docs/screenshots/08-motorik.jpg)

#### 10. Studio Kreativitas

![ 10. Studio Kreativitas ](docs/screenshots/09-kreatif.jpg)

#### 11. Ruang Orang Tua

![ 11. Ruang Orang Tua ](docs/screenshots/10-laporan-orang-tua.jpg)

#### 12. Tampilan HP (emulasi Chromium)

![ 12. Tampilan HP (emulasi Chromium) ](docs/screenshots/11-hp.jpg)
<!-- SCREENSHOTS:END -->

Pengujian struktur 6.000 soal acak telah lulus. Pengujian Chromium otomatis mencakup delapan modul, laporan, penyimpanan dan offline. Pengujian perangkat fisik tetap diperlukan.

## Privasi dan batasan

Tidak ada akun, iklan, analitik, atau pengiriman foto. Riwayat dan foto opsional berada dalam localStorage per browser/origin; dapat dihapus lewat ruang orang tua. Foto dapat terlihat oleh pengguna perangkat yang sama. Narasi memakai suara Indonesia lokal jika tersedia, bukan rekaman suara keluarga. Ruang orang tua belum memakai PIN. Tidak mengukur IQ atau diagnosis. Instalasi PWA, perangkat fisik, dan manfaat pedagogis masih perlu diuji.
