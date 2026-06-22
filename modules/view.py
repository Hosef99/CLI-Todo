from model.task import Task

def view_task(tasks: list[Task]) -> None:
    for task in tasks:
        print(f"- [{"x" if task.completed else " "}] {task.title}")
