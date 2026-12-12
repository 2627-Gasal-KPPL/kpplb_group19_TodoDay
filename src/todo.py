import sys
from datetime import date, datetime
from pathlib import Path

TODO_FILE = Path("data/todo.txt")  # one task per line: date|title
DONE_FILE = Path("data/done.txt")  # task date|title|completion date
FILE_ENCODING = "utf-8"
DATE_FORMAT = "%Y-%m-%d"

HELP_TEXT = """TodoDay commands:
    add <title>                  Add a task (dated today)
    add <title> - <YYYY-MM-DD>   Add a task for a specific date
    list                         Show unfinished tasks
    done <number>                Mark a task as done
    delete <number>              Delete a task
    count                        Show pending and completed counts
    day                          Show all tasks (pending and done) for today
    day <YYYY-MM-DD>             Show all tasks on a specific date
    help                         Show this commands"""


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
    return [line.split("|") for line in lines if line.strip()]


def save_tasks(path, tasks):
    """Rewrite the whole task file."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding=FILE_ENCODING) as file:
        for task in tasks:
            file.write("|".join(task) + "\n")


def add_task(text):
    title, delimiter, date_text = text.strip().rpartition(" - ")
    if not delimiter:  # no " - ", so the whole text is the title
        title, date_text = date_text, date.today().isoformat()
    title, date_text = title.strip(), date_text.strip()

    if not title or "|" in title:
        print("Error: title must not be empty or contain '|'.")
    elif parse_date(date_text) is None:
        print("Error: date must be a valid YYYY-MM-DD.")
    else:
        tasks = load_tasks(TODO_FILE)
        tasks.append([date_text, title])
        save_tasks(TODO_FILE, tasks)
        print(f'Task added: "{title}" ({date_text})')


def list_tasks():
    tasks = load_tasks(TODO_FILE)
    if not tasks:
        print("No pending tasks.")
    for number, (task_date, title) in enumerate(tasks, start=1):
        print(f"{number}. {title} ({task_date})")


def delete_task(raw_number):
    tasks = load_tasks(TODO_FILE)
    if not (raw_number.isdigit() and 1 <= int(raw_number) <= len(tasks)):
        print(f"Error: task number '{raw_number}' does not exist.")
        return

    _, title = tasks.pop(int(raw_number) - 1)
    save_tasks(TODO_FILE, tasks)
    print(f'Task deleted: "{title}"')


def mark_done(raw_number):
    tasks = load_tasks(TODO_FILE)
    if not (raw_number.isdigit() and 1 <= int(raw_number) <= len(tasks)):
        print(f"Error: task number '{raw_number}' does not exist.")
        return

    task_date, title = tasks.pop(int(raw_number) - 1)
    done_tasks = load_tasks(DONE_FILE)
    done_tasks.append([task_date, title, date.today().isoformat()])
    # Write done.txt first: if the program stops midway, the task is
    # recorded twice instead of being lost.
    save_tasks(DONE_FILE, done_tasks)
    save_tasks(TODO_FILE, tasks)
    print(f'Task done: "{title}"')


def count_tasks():
    print(f"Pending: {len(load_tasks(TODO_FILE))} | " 
          f"Completed: {len(load_tasks(DONE_FILE))}")


def tasks_by_date(raw_date=""):
    """Show every task (pending and done) dated today or on the given date."""
    target_date = parse_date(raw_date) if raw_date else date.today()
    if target_date is None:
        print("Error: date must be a valid YYYY-MM-DD.")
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
        print(f"No tasks on {target_text}.")
    for number, (_, title) in pending_tasks:
        print(f"[ ] {number}. {title}")
    for _, title, finished_date in done_tasks:
        print(f"[x] {title} (done {finished_date})")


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
        print(f"Error: unknown command '{command}'.")
        show_help()


if __name__ == "__main__":
    main()
