# Requirements TodoDay

## Kebutuhan Fungsional
| Kode | Pengguna | Kebutuhan Pengguna | Kebutuhan Fungsional |
|---|---|---|---|
| R1 | Pengguna | Menambahkan tugas baru | Sistem menyimpan tugas ke daftar dan menampilkan konfirmasi |
| R2 | Pengguna | Melihat tugas yang belum selesai | Sistem menampilkan daftar tugas beserta nomornya |
| R3 | Pengguna | Menghapus tugas | Sistem menghapus tugas berdasarkan nomor |
| R4 | Pengguna | Menandai tugas selesai | Sistem mencatat tugas ke `done.txt` beserta tanggal selesai, lalu menghapusnya dari daftar tugas yang belum selesai |
| R5 | Pengguna | Melihat jumlah tugas | Sistem menampilkan jumlah tugas tertunda dan tugas selesai |
| R6 | Pengguna | Melihat tugas pada hari tertentu | Sistem menampilkan daftar tugas berdasarkan hari yang telah disimpan oleh user |
| R7 | Pengguna | Mengetahui cara memakai aplikasi | Sistem menampilkan daftar perintah yang tersedia |

## Kebutuhan Non-Fungsional
 
| Kode | Atribut/Nama | Deskripsi | Alasan dipilih |
|---|---|---|---|
| R8 | Performance | Setiap perintah selesai dijalankan maksimal 1 detik untuk daftar hingga 1.000 tugas | Pengguna CLI mengharapkan respons cepat agar pekerjaan di terminal tidak terhambat |
| R9 | Reliability | Tugas yang diselesaikan dicatat ke `done.txt` terlebih dahulu sebelum dihapus dari `todo.txt` | Mencegah tugas hilang jika proses terhenti di tengah jalan |
| R10 | Usability | Setiap perintah menampilkan pesan yang jelas saat berhasil maupun gagal, dan petunjuk tersedia lewat perintah `help` | Pengguna baru dapat memahami hasil perintah tanpa dokumentasi tambahan |
| R11 | Compatibility | Aplikasi berjalan di Python 3 dan mendukung teks UTF-8 | Tugas dapat ditulis dengan berbagai karakter di berbagai sistem operasi |
