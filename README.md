# TodoDay 🗂️

TodoDay adalah aplikasi to-do list berbasis CLI (*Command Line Interface*). Pengguna dapat menambah, melihat, menyelesaikan, dan menghapus tugas langsung dari terminal, serta melihat jumlah tugas yang tertunda dan sudah selesai.

Final Project KPPL - Group 19
- Salsabila Shafadelarosa
- Nasywa Zhafirah

## Features

- Menambah tugas (tanggal hari ini atau tanggal tertentu)
- Melihat daftar tugas yang belum selesai
- Menandai tugas sebagai selesai
- Menghapus tugas
- Melihat jumlah tugas tertunda dan selesai
- Melihat semua tugas (tertunda dan selesai) pada hari ini atau tanggal tertentu
- Melihat daftar perintah (`help`)

## How to Run

Jalankan perintah dari **folder utama proyek** (bukan dari dalam `src/`), karena folder `data/` dibuat relatif terhadap lokasi kamu menjalankan program.

```
python src/todo.py <perintah> [argumen]
```

*Di Windows bisa juga memakai `py src/todo.py <perintah>`.*

Jika dijalankan tanpa perintah, program menampilkan daftar bantuan.

## Commands

| Perintah | Fungsi | Contoh |
|---|---|---|
| `add <judul>` | Tambah tugas dengan tanggal hari ini | `python src/todo.py add Belajar KPPL` |
| `add <judul> - <YYYY-MM-DD>` | Tambah tugas untuk tanggal tertentu | `python src/todo.py add Final Project KPPL - 2026-12-06` |
| `list` | Tampilkan tugas yang belum selesai beserta nomornya | `python src/todo.py list` |
| `done <nomor>` | Tandai tugas selesai | `python src/todo.py done 2` |
| `delete <nomor>` | Hapus tugas | `python src/todo.py delete 1` |
| `count` | Tampilkan jumlah tugas tertunda dan selesai | `python src/todo.py count` |
| `day` | Tampilkan semua tugas hari ini | `python src/todo.py day` |
| `day <YYYY-MM-DD>` | Tampilkan semua tugas pada tanggal tertentu | `python src/todo.py day 2026-12-10` |
| `help` | Tampilkan daftar perintah | `python src/todo.py help` |

Catatan: nomor pada `done` dan `delete` adalah nomor yang tampil di hasil `list` (atau `day`).

## Usage Examples

```
$ python src/todo.py add Belajar KPPL
Tugas ditambahkan: "Belajar KPPL" (2026-12-13)
 
$ python src/todo.py list
1. Belajar KPPL (2026-12-13)
 
$ python src/todo.py done 1
Tugas ditandai selesai
 
$ python src/todo.py count
Tertunda: 0, Selesai: 1
 
$ python src/todo.py day
[x] Belajar KPPL (selesai 2026-12-13)
```

Pada perintah `day`, tugas yang belum selesai ditandai `[ ]` (beserta nomornya) dan yang sudah selesai ditandai `[x]`.

## Error Messages

| Situasi | Pesan |
|---|---|
| Judul kosong | `Judul tidak boleh kosong` |
| Judul memuat `\|` | `Judul tidak boleh mengandung '\|'` |
| Format tanggal salah | `Format tanggal tidak valid, gunakan YYYY-MM-DD` |
| Nomor tugas tidak ada | `Tugas tidak ditemukan` |
| Nomor bukan angka | `Masukkan nomor yang valid` |
| Belum ada tugas | `Belum ada tugas` |
| Tidak ada tugas pada tanggal tertentu | `Tidak ada tugas pada tanggal <tanggal>` |
| Perintah tidak dikenal | `Perintah tidak dikenal. Ketik help untuk melihat daftar perintah` |

Format tanggal harus lengkap dengan nol di depan, misalnya `2026-01-05` (bukan `2026-1-5`).

## Data Storage

Data disimpan dalam file teks UTF-8 di folder `data/` (dibuat otomatis saat pertama kali dipakai). Setiap baris adalah satu tugas, dengan pemisah `|`.

`data/todo.txt` (tugas belum selesai), format `tanggal|judul`:

```
2026-12-06|Belajar KPPL
2026-12-10|Kerjakan laporan KPPL
```

`data/done.txt` (tugas selesai), format `tanggal tugas|judul|tanggal selesai`:

```
2026-12-07|Push tugas KPPL|2026-12-07
```

Saat tugas ditandai selesai, program menulis ke `done.txt` lebih dulu sebelum menghapusnya dari `todo.txt`. Jika program berhenti di tengah proses, tugas hanya tercatat dua kali dan tidak hilang.

## Code Structure

| Function | Fungsi |
|---|---|
| `add_task()` | Validasi judul dan tanggal, lalu menyimpan tugas baru |
| `list_tasks()` | Menampilkan tugas belum selesai beserta nomornya |
| `delete_task()` | Menghapus tugas berdasarkan nomor |
| `mark_done()` | Menulis tugas ke `done.txt`, lalu menghapusnya dari `todo.txt` |
| `count_tasks()` | Menghitung isi `todo.txt` dan `done.txt` |
| `tasks_by_date()` | Menampilkan tugas pada hari ini atau tanggal tertentu |
| `show_help()` | Menampilkan daftar perintah |
| `parse_date()` | Mengecek format tanggal `YYYY-MM-DD` |
| `load_tasks()` / `save_tasks()` | Membaca dan menulis file tugas (UTF-8) |
| `main()` | Membaca perintah dari terminal dan memanggil function yang sesuai |

## Repository Structure

```
.
├── README.md
├── docs/        # plan, requirements, use case, design, testing
└── src/
    └── todo.py  # program utama
```

## Testing

Lihat `docs/05_testing.md`.
