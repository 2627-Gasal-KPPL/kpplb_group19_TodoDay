import re
import sys
from datetime import date, datetime
from pathlib import Path

TODO_FILE = Path("data/todo.txt")  # one task per line: date|title
DONE_FILE = Path("data/done.txt")  # task date|title|completion date
FILE_ENCODING = "utf-8"
DATE_FORMAT = "%Y-%m-%d"

HELP_TEXT = """Command TodoDay:
    add <judul>                  Tambah tugas (tanggal hari ini)
    add <judul> - <YYYY-MM-DD>   Tambah tugas untuk tanggal tertentu
    list                         Tampilkan tugas yang belum selesai
    done <nomor>                 Tandai tugas selesai
    delete <nomor>               Hapus tugas
    count                        Tampilkan jumlah tugas tertunda dan selesai
    day                          Tampilkan semua tugas (tertunda dan selesai) hari ini
    day <YYYY-MM-DD>             Tampilkan semua tugas pada tanggal tertentu
    help                         Tampilkan daftar command

Contoh pemakaian:
    python src/todo.py add Final Project KPPL
    python src/todo.py add Final Project KPPL - 2026-12-06
    python src/todo.py list
    python src/todo.py done 2
    python src/todo.py delete 1
    python src/todo.py count
    python src/todo.py day
    python src/todo.py day 2026-12-10
    python src/todo.py help"""


def parse_date(text):
    """Return a date if text is a valid YYYY-MM-DD, otherwise None."""
    try:
        parsed = datetime.strptime(text, DATE_FORMAT).date()
    except ValueError:
        return None
    # strptime accepts "2026-1-5", but the files need zero-padded dates.
    return parsed if parsed.isoformat() == text else None


def load_tasks(path):
    """Read a task file into a list of field lists; a missing file is empty."""
    try:
        with open(path, encoding=FILE_ENCODING) as file:
            lines = file.read().splitlines()
    except FileNotFoundError:
        return []
    tasks = [line.split("|") for line in lines if line.strip()]
    field_count = 3 if path == DONE_FILE else 2
    if any(len(task) != field_count for task in tasks):
        sys.exit(f"Data di {path} rusak")
    return tasks


def save_tasks(path, tasks):
    """Rewrite the whole task file."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding=FILE_ENCODING) as file:
        for task in tasks:
            file.write("|".join(task) + "\n")


def add_task(text):
    title, delimiter, date_text = text.strip().rpartition(" - ")
    # A suffix that is not shaped like a date is part of the title.
    if not delimiter or not re.fullmatch(r"\d+-\d+-\d+", date_text.strip()):
        title, date_text = text, date.today().isoformat()
    title, date_text = title.strip(), date_text.strip()

    if not title:
        print("Judul tidak boleh kosong")
    elif "|" in title:
        print("Judul tidak boleh mengandung '|'")
    elif parse_date(date_text) is None:
        print("Format tanggal tidak valid, gunakan YYYY-MM-DD")
    else:
        tasks = load_tasks(TODO_FILE)
        tasks.append([date_text, title])
        save_tasks(TODO_FILE, tasks)
        print(f'Tugas ditambahkan: "{title}" ({date_text})')


def list_tasks():
    tasks = load_tasks(TODO_FILE)
    if not tasks:
        print("Belum ada tugas")
    for number, (task_date, title) in enumerate(tasks, start=1):
        print(f"{number}. {title} ({task_date})")


def delete_task(raw_number):
    tasks = load_tasks(TODO_FILE)
    if not raw_number.isdigit():
        print("Masukkan nomor yang valid")
        return
    if not 1 <= int(raw_number) <= len(tasks):
        print("Tugas tidak ditemukan")
        return

    tasks.pop(int(raw_number) - 1)
    save_tasks(TODO_FILE, tasks)
    print("Tugas dihapus")


def mark_done(raw_number):
    tasks = load_tasks(TODO_FILE)
    if not raw_number.isdigit():
        print("Masukkan nomor yang valid")
        return
    if not 1 <= int(raw_number) <= len(tasks):
        print("Tugas tidak ditemukan")
        return

    task_date, title = tasks.pop(int(raw_number) - 1)
    done_tasks = load_tasks(DONE_FILE)
    done_tasks.append([task_date, title, date.today().isoformat()])
    # Write done.txt first: if the program stops midway, the task is
    # recorded twice instead of being lost.
    save_tasks(DONE_FILE, done_tasks)
    save_tasks(TODO_FILE, tasks)
    print("Tugas ditandai selesai")


def count_tasks():
    print(f"Tertunda: {len(load_tasks(TODO_FILE))}, " 
          f"Selesai: {len(load_tasks(DONE_FILE))}")


def tasks_by_date(raw_date=""):
    """Show every task (pending and done) dated today or on the given date."""
    target_date = parse_date(raw_date) if raw_date else date.today()
    if target_date is None:
        print("Format tanggal tidak valid, gunakan YYYY-MM-DD")
        return
    target_text = target_date.isoformat()

    # Pending numbers follow the order in todo.txt so they work with done/delete.
    pending_tasks = [
        (number, task)
        for number, task in enumerate(load_tasks(TODO_FILE), start=1)
        if task[0] == target_text
    ]
    done_tasks = [task for task in load_tasks(DONE_FILE) if task[0] == target_text]

    if not pending_tasks and not done_tasks:
        print(f"Tidak ada tugas pada tanggal {target_text}")
    for number, (_, title) in pending_tasks:
        print(f"[ ] {number}. {title}")
    for _, title, finished_date in done_tasks:
        print(f"[x] {title} (selesai {finished_date})")


def show_help():
    print(HELP_TEXT)


COMMANDS_WITHOUT_ARGUMENT = {
    "list": list_tasks,
    "count": count_tasks,
    "help": show_help,
}

COMMANDS_WITH_ARGUMENT = {
    "add": add_task,
    "done": mark_done,
    "delete": delete_task,
    "day": tasks_by_date,
}


def main():
    command, *arguments = sys.argv[1:] or ["help"]
    argument_text = " ".join(arguments)

    if command in COMMANDS_WITHOUT_ARGUMENT:
        COMMANDS_WITHOUT_ARGUMENT[command]()
    elif command in COMMANDS_WITH_ARGUMENT:
        COMMANDS_WITH_ARGUMENT[command](argument_text)
    else:
        print("Perintah tidak dikenal. Ketik help untuk melihat daftar perintah")
        show_help()


if __name__ == "__main__":
    main()