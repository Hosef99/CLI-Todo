import json
from model.task import Task

def dump_json(tasks: list[Task]) -> None:
    json_obj: list[dict] = []
    for task in tasks:
        json_dict: dict = {}
        json_dict["title"] = task.title
        json_dict["completed"] = task.completed
        json_obj.append(json_dict)
    with open("storage.json", "w") as file:
        json.dump(json_obj, file, indent=4)

def read_json() -> list[Task]:
    ret: list[Task] = []
    with open("storage.json", "r") as file:
        data = json.load(file)
    for entry in data:
        ret.append(Task(entry["title"], entry["completed"]))
    return ret
