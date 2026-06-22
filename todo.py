import sys
from pathlib import Path

from model.task import Task
import modules.add
import modules.view
import modules.file

tasks: list[Task] = []

def main():
    global tasks
    argc: int = len(sys.argv)
    if (argc == 1):
        print("Usage: python todo.py [action]")
        sys.exit(1)

    file_path = Path("storage.json")

    if (file_path.is_file()):
        tasks = modules.file.read_json()

    action = sys.argv[1]
    if (action == "add"):
        modules.add.add_task(tasks)
        sys.exit(0)
    elif (action == "view"):
        modules.view.view_task(tasks)
        sys.exit(0)
    else:
        print("Action not allowed.")
        sys.exit(1)

if __name__ == "__main__":
    main()
