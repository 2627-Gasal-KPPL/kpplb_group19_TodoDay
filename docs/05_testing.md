# Testing: TodoDay

## Test Cases (Run 1)
| ID | Req | Input | Expected | Actual | Result |
|----|-----|-------|----------|--------|--------|
| T1 | R2 | `list` (belum ada tugas) | Pesan bahwa belum ada tugas yang tertunda | Belum ada tugas | Pass |
| T2 | R5 | `count` (belum ada file) | Jumlah tertunda 0 dan selesai 0 | Tertunda: 0, Selesai: 0 | Pass |
| T3 | R6 | `day` (belum ada tugas) | Pesan bahwa tidak ada tugas pada hari ini | Tidak ada tugas pada tanggal 2026-12-14 | Pass |
| T4 | R1 | `add Belajar KPPL` | Tugas tersimpan dengan tanggal hari ini dan tampil konfirmasi | Format tanggal tidak valid (tugas tidak tersimpan) | Fail |
| T5 | R1 | `add Final Project KPPL - 2026-12-06` | Tugas tersimpan dengan tanggal 2026-12-06 dan tampil konfirmasi | Format tanggal tidak valid (tugas tidak tersimpan) | Fail |
| T6 | R1 | `add Kerjakan laporan - 2026-12-10` | Tugas tersimpan dengan tanggal 2026-12-10 dan tampil konfirmasi | Format tanggal tidak valid (tugas tidak tersimpan) | Fail |
| T7 | R1, R10 | `add` (tanpa judul) | Pesan error yang jelas, tidak ada tugas tersimpan | Judul tidak boleh kosong | Pass |
| T8 | R1, R10 | `add Beli camilan - 2026-02-30` (tanggal tidak ada) | Pesan error tanggal, tidak ada tugas tersimpan | Format tanggal tidak valid, gunakan YYYY-MM-DD | Pass |
| T9 | R1, R10 | `add Beli camilan - 2026-1-5` (format tanggal salah) | Pesan error tanggal, tidak ada tugas tersimpan | Format tanggal tidak valid, gunakan YYYY-MM-DD | Pass |
| T10 | R1, R10 | `add "Beli\|camilan"` (judul mengandung `\|`) | Pesan error yang jelas, tidak ada tugas tersimpan | Judul tidak boleh mengandung '\|' | Pass |
| T11 | R2 | `list` | Tiga tugas tampil dengan nomor 1 sampai 3 beserta tanggalnya | Belum ada tugas | Fail |
| T12 | R1 | Buka isi `data/todo.txt` | Tiga baris berformat `tanggal\|judul` | File tidak ada | Fail |
| T13 | R4 | `done 1` | Tugas nomor 1 ditandai selesai dan tampil konfirmasi | Tugas tidak ditemukan | Fail |
| T14 | R4 | `list` | Hanya dua tugas yang tersisa, "Belajar KPPL" tidak muncul | Belum ada tugas | Fail |
| T15 | R4 | Buka isi `data/done.txt` | Satu baris berisi tanggal tugas, judul, dan tanggal selesai | File tidak ada | Fail |
| T16 | R4, R10 | `done 99` | Pesan error yang jelas, data tidak berubah | Tugas tidak ditemukan | Pass |
| T17 | R4, R10 | `done 0` | Pesan error yang jelas, data tidak berubah | Tugas tidak ditemukan | Pass |
| T18 | R4, R10 | `done abc` | Pesan error yang jelas, data tidak berubah | Masukkan nomor yang valid | Pass |
| T19 | R4, R10 | `done` (tanpa nomor) | Pesan error yang jelas, data tidak berubah | Masukkan nomor yang valid | Pass |
| T20 | R4, R10 | `done -1` | Pesan error yang jelas, data tidak berubah | Masukkan nomor yang valid | Pass |
| T21 | R3 | `delete 2` | Tugas nomor 2 ("Kerjakan laporan") terhapus dan tampil konfirmasi | Tugas tidak ditemukan | Fail |
| T22 | R3 | `list` | Hanya satu tugas yang tersisa, "Final Project KPPL" | Belum ada tugas | Fail |
| T23 | R3, R10 | `delete 99` | Pesan error yang jelas, data tidak berubah | Tugas tidak ditemukan | Pass |
| T24 | R3, R10 | `delete abc` | Pesan error yang jelas, data tidak berubah | Masukkan nomor yang valid | Pass |
| T25 | R3, R10 | `delete` (tanpa nomor) | Pesan error yang jelas, data tidak berubah | Masukkan nomor yang valid | Pass |
| T26 | R5 | `count` | Tertunda 1 dan selesai 1 | Tertunda: 0, Selesai: 0 | Fail |
| T27 | R6 | `day 2026-12-06` | "Final Project KPPL" tampil sebagai tugas belum selesai bernomor 1 | Format tanggal tidak valid, gunakan YYYY-MM-DD | Fail |
| T28 | R6 | `day` | "Belajar KPPL" tampil sebagai tugas selesai dengan tanggal selesai | Tidak ada tugas pada tanggal 2026-12-14 | Fail |
| T29 | R6 | `day 2026-12-25` (tidak ada tugas) | Pesan bahwa tidak ada tugas pada tanggal itu | Format tanggal tidak valid, gunakan YYYY-MM-DD | Fail |
| T30 | R6, R10 | `day abc` | Pesan error tanggal | Format tanggal tidak valid, gunakan YYYY-MM-DD | Pass |
| T31 | R7 | `help` | Daftar semua perintah tampil | Daftar perintah tampil | Pass |
| T32 | R7, R10 | (tanpa perintah) | Daftar perintah tampil, aplikasi tidak crash | Daftar perintah tampil | Pass |
| T33 | R7, R10 | `foo` (perintah tidak dikenal) | Pesan error dan daftar perintah, aplikasi tidak crash | Hanya pesan error, daftar perintah tidak tampil | Fail |
| T34 | R11 | `add Tugas PBO 📚`, lalu `list`, lalu cek bahwa `data/todo.txt` berformat UTF-8 | Tugas tersimpan dan tampil dengan benar, file valid UTF-8 | Format tanggal tidak valid (tugas tidak tersimpan); `todo.txt` tidak ada | Fail |
| T35 | R1 | `add Meeting - Review` (judul mengandung ` - ` tanpa tanggal) | Tugas tersimpan dengan judul lengkap "Meeting - Review" dan tanggal hari ini | Format tanggal tidak valid (tugas tidak tersimpan) | Fail |
| T36 | R11 | `python --version` | Python 3 | Python 3.14.6 | Pass |
| T37 | R8 | Isi `data/todo.txt` dengan 1.000 tugas, lalu jalankan `list`, `count`, `day`, `done 1000`, `delete 999`, `add Tugas baru` | Setiap perintah selesai maksimal 1 detik | Semua selesai dalam 19–22 ms (`add` gagal karena bug tanggal) | Pass |
| T38 | R9 | Jalankan `done 1` dengan penulisan `todo.txt` dipaksa gagal (disimulasikan dengan skrip kecil) | Tugas sudah tercatat di `done.txt` dan tidak hilang dari `todo.txt` | Tercatat di `done.txt` dan tetap ada di `todo.txt` | Pass |
| T39 | R10 | `list` saat `data/todo.txt` berisi baris rusak (tanpa `\|`) | Pesan error yang jelas, aplikasi tidak crash | Crash: `ValueError: not enough values to unpack` | Fail |

## Run 2 (after fixing add feature, T33, T35, T39)
| ID | Actual | Result |
|----|--------|--------|
| T4 | Tugas ditambahkan: "Belajar KPPL" (2026-12-14) | Pass |
| T5 | Tugas ditambahkan: "Final Project KPPL" (2026-12-06) | Pass |
| T6 | Tugas ditambahkan: "Kerjakan laporan" (2026-12-10) | Pass |
| T11 | Tiga tugas tampil bernomor 1 sampai 3 beserta tanggalnya | Pass |
| T12 | Tiga baris berformat `tanggal\|judul` | Pass |
| T13 | Tugas ditandai selesai | Pass |
| T14 | Tersisa "Final Project KPPL" dan "Kerjakan laporan" | Pass |
| T15 | `2026-12-14\|Belajar KPPL\|2026-12-14` | Pass |
| T21 | Tugas dihapus | Pass |
| T22 | 1. Final Project KPPL (2026-12-06) | Pass |
| T26 | Tertunda: 1, Selesai: 1 | Pass |
| T27 | [ ] 1. Final Project KPPL | Pass |
| T28 | [x] Belajar KPPL (selesai 2026-12-14) | Pass |
| T29 | Tidak ada tugas pada tanggal 2026-12-25 | Pass |
| T33 | Pesan error dan daftar perintah tampil | Pass |
| T34 | Tugas tersimpan dan tampil benar, file valid UTF-8 | Pass |
| T35 | Tugas ditambahkan: "Meeting - Review" (2026-12-14) | Pass |
| T39 | Data di data/todo.txt rusak | Pass |
 
## Summary
39 test cases. Run 1: 21 pass, 18 fail. Run 2: semua pass.
