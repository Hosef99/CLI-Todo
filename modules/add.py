import modules.file
from model.task import Task

def add_task(tasks: list[Task]) -> None:
    title = input("Title of new task: ")
    tasks.append(Task(title))
    modules.file.dump_json(tasks)

