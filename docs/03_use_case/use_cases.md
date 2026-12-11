# Use Case: TodoDay

![Diagram use case](use_case_diagram.png)

## UC1: Menambah Tugas
- **Aktor:** Pengguna
- **Kebutuhan:** R1, R10, R11
- **Langkah utama:**
  1. Pengguna mengetik `add <judul>` (opsional: `add <judul> - <YYYY-MM-DD>`)
  2. Aplikasi menyimpan tugas baru ke `todo.txt` (beserta tanggal jika diisi)
  3. Aplikasi menampilkan "Tugas <nomor> ditambahkan: <judul>"
- **Input salah:**
  - Judul kosong: aplikasi menampilkan "Judul tidak boleh kosong"
  - Format tanggal salah: aplikasi menampilkan "Format tanggal tidak valid, gunakan YYYY-MM-DD"

## UC2: Melihat Daftar Tugas
- **Aktor:** Pengguna
- **Kebutuhan:** R2, R8, R10
- **Langkah utama:**
  1. Pengguna mengetik `list`
  2. Aplikasi membaca tugas yang belum selesai dari `todo.txt`
  3. Aplikasi menampilkan daftar tugas beserta nomornya
- **Input salah:**
  - Belum ada tugas: aplikasi menampilkan "Belum ada tugas"

## UC3: Menghapus Tugas
- **Aktor:** Pengguna
- **Kebutuhan:** R3, R10
- **Langkah utama:**
  1. Pengguna mengetik `delete <nomor>`
  2. Aplikasi mencari tugas berdasarkan nomor
  3. Aplikasi menghapus tugas dari `todo.txt`
  4. Aplikasi menampilkan "Tugas <nomor> dihapus"
- **Input salah:**
  - Nomor tidak ditemukan: aplikasi menampilkan "Tugas tidak ditemukan"
  - Bukan angka: aplikasi menampilkan "Masukkan nomor yang valid"

## UC4: Menandai Tugas Selesai
- **Aktor:** Pengguna
- **Kebutuhan:** R4, R9, R10
- **Langkah utama:**
  1. Pengguna mengetik `done <nomor>`
  2. Aplikasi mencari tugas berdasarkan nomor
  3. Aplikasi mencatat tugas beserta tanggal selesai (format YYYY-MM-DD) ke `done.txt`
  4. Aplikasi menghapus tugas dari `todo.txt`
  5. Aplikasi menampilkan "Tugas <nomor> ditandai selesai"
- **Input salah:**
  - Nomor tidak ditemukan: aplikasi menampilkan "Tugas tidak ditemukan"
  - Bukan angka: aplikasi menampilkan "Masukkan nomor yang valid"

## UC5: Melihat Jumlah Tugas
- **Aktor:** Pengguna
- **Kebutuhan:** R5, R10
- **Langkah utama:**
  1. Pengguna mengetik `count`
  2. Aplikasi menghitung isi `todo.txt` dan `done.txt`
  3. Aplikasi menampilkan "Tertunda: <x>, Selesai: <y>"
- **Input salah:**
  - File belum ada: aplikasi menganggap jumlahnya 0

## UC6: Melihat Tugas di Tanggal Tertentu
- **Aktor:** Pengguna
- **Kebutuhan:** R6, R10
- **Langkah utama:**
  1. Pengguna mengetik `day <YYYY-MM-DD>`
  2. Aplikasi mencari tugas yang disimpan dengan tanggal tersebut
  3. Aplikasi menampilkan daftar tugas pada tanggal itu
- **Input salah:**
  - Format tanggal salah: aplikasi menampilkan "Format tanggal tidak valid, gunakan YYYY-MM-DD"
  - Tidak ada tugas pada tanggal itu: aplikasi menampilkan "Tidak ada tugas pada tanggal <tanggal>"

## UC7: Melihat Bantuan
- **Aktor:** Pengguna
- **Kebutuhan:** R7, R10
- **Langkah utama:**
  1. Pengguna mengetik `help`
  2. Aplikasi menampilkan daftar perintah yang tersedia beserta contoh pemakaiannya
- **Input salah:**
  - Perintah tidak dikenal: aplikasi menampilkan "Perintah tidak dikenal. Ketik help untuk melihat daftar perintah"
