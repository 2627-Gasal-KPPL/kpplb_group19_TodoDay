# Design: TodoDay

## Commands

| Command | Fungsi | Contoh |
|---|---|---|
| `add <judul>` | Menambah tugas baru tanpa tanggal (otomatis dicatat tanggal hari ini) | `add Final Project KPPL` |
| `add <judul> - <YYYY-MM-DD>` | Menambah tugas baru untuk tanggal tertentu | `add Final Project KPPL - 2026-12-06` |
| `list` | Menampilkan tugas yang belum selesai beserta nomornya | `list` |
| `done <nomor>` | Menandai tugas selesai dan memindahkannya ke `done.txt` | `done 2` |
| `delete <nomor>` | Menghapus tugas berdasarkan nomor | `delete 1` |
| `count` | Menampilkan jumlah tugas tertunda dan selesai | `count` |
| `day` | Menampilkan tugas untuk hari ini | `day` |
| `day <YYYY-MM-DD>` | Menampilkan tugas pada tanggal tertentu | `day 2026-12-10` |
| `help` | Menampilkan daftar perintah yang tersedia | `help` |

## Data Storage

Tugas disimpan dalam dua file teks (UTF-8) di folder `data/`. Setiap baris adalah satu tugas, dengan pemisah `|`.

`todo.txt` berisi tugas yang belum selesai, dengan format `tanggal|judul`:

```
2026-12-06|Belajar KPPL
2026-12-10|Kerjakan laporan KPPL
2026-12-12|Beli camilan
```

`done.txt` berisi tugas yang sudah selesai, dengan format `tanggal tugas|judul|tanggal selesai`:

```
2026-12-07|Push tugas KPPL|2026-12-07
```

Nomor tugas pada `list`, `done`, dan `delete` adalah urutan baris di `todo.txt` (dimulai dari 1).

## Code Structure

| Function | Job | Req |
|---|---|---|
| `add_task()` | Validasi judul dan tanggal, lalu menyimpan tugas baru | R1, R10 |
| `list_tasks()` | Menampilkan tugas belum selesai beserta nomornya | R2 |
| `delete_task()` | Menghapus tugas berdasarkan nomor | R3 |
| `mark_done()` | Menulis tugas ke `done.txt` dulu, lalu menghapusnya dari `todo.txt` | R4, R9 |
| `count_tasks()` | Menghitung isi `todo.txt` dan `done.txt` | R5 |
| `tasks_by_date()` | Menampilkan tugas pada hari ini atau tanggal tertentu | R6 |
| `show_help()` | Menampilkan daftar perintah | R7, R10 |
| `parse_date()` | Mengecek format tanggal `YYYY-MM-DD` | R1, R6 |
| `load_tasks()` | Membaca file tugas dengan encoding UTF-8 | R8, R11 |
| `save_tasks()` | Menulis ulang file tugas dengan encoding UTF-8 | R9, R11 |
| `main()` | Membaca perintah dari terminal dan memanggil function yang sesuai | R10 |
