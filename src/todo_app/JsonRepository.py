from .repo import ToDoRepository
from .domain import Todo, Status
from collections import OrderedDict
from typing import Optional, Iterable
import json
from pathlib import Path

root_dir = Path(__file__).resolve().parents[2]
json_dir = root_dir / "json_files" 

class JsonRepository(ToDoRepository):
    def __init__(self) -> None:
        self.file_path = json_dir / "JSONRepo.json"
        if not self.file_path.exists():
            with open(self.file_path, "w", encoding="utf-8") as file:
                json.dump([], file)
    
    def create(self, todo: Todo) -> bool:
        with open(self.file_path, "r", encoding="utf-8") as file:
            todos = json.load(file)

        if any(t["id"] == todo.id for t in todos):
            raise ValueError(f"todo with id {todo.id} already exists")
        
        data = {
            "id": todo.id,
            "name": todo.name,
            "created_at": str(todo.created_at),
            "due_date": str(todo.due_date),
            "status": todo.status,
            "tags": todo.tags
        }
        todos.append(data)
        
        with open(self.file_path, "w", encoding="utf-8") as file:
            json.dump(todos, file, indent=4)
        return True


    def get(self, todo_id: str):
        with open(self.file_path, "r", encoding="utf-8") as file:
            todos = json.load(file)

        raw_todo = next((todo for todo in todos if todo["id"] == todo_id), None)
        if raw_todo is None:
            raise Exception(f"todo with id {todo_id} not found")
        else:
            todo_obj = Todo.from_dict(raw_todo)
            return todo_obj


    def update(self, todo: Todo, todo_id) -> bool:
        with open(self.file_path, "r", encoding="utf-8") as file:
            todos = json.load(file)
        
        data = {
            "id": todo_id,
            "name": todo.name,
            "created_at": str(todo.created_at),
            "due_date": str(todo.due_date),
            "status": todo.status,
            "tags": todo.tags
        }

        for i, todo_item in enumerate(todos):
            if todo_item["id"] == todo_id:
                todos[i] = data
                with open(self.file_path, "w", encoding="utf-8") as file:
                    json.dump(todos, file, indent=4)
                    return True
        return False
        

    def delete(self, todo_id: str) -> bool:
        with open(self.file_path, "r", encoding="utf-8") as file:
            todos = json.load(file)
            
        for i, todo_item in enumerate(todos):
            if todo_item["id"] == todo_id:
                todos.pop(i)
                with open(self.file_path, "r", encoding="utf-8") as file:
                    json.dump(todos, file, indent=4)
                    return True
        return False

    def list(
        self,
            *,
            status: Optional[str] = None,
            tag: Optional[str] = None,
            q: Optional[str] = None
        ):
        with open(self.file_path, "r", encoding="utf-8") as file:
            todos = json.load(file)

            if status is not None:
                todos = [t for t in todos if t.get("status") == status]

            if tag is not None:
                todos = [t for t in todos if tag in t.get("tags", [])]

            if q is not None:
                needle = q.casefold()
                todos = [t for t in todos if needle in t.get("name", "").casefold()]

            return [Todo.from_dict(todo) for todo in todos]


# checks for making sure the code works
if __name__ == "__main__":
    from datetime import datetime
    repo = JsonRepository()
    todo = Todo("jonas-task2", datetime(2025, 9, 24))
    #repo.create(todo)
    todo2 = Todo("jonas-task2", datetime(2025, 9, 24))
    #repo.create(todo2)

    repo.get("f27f2761-28ab-48c3-9170-19633a09c7d1")
    repo.update(Todo("listcheck", datetime(2025, 1, 24)), "f91a5a80-dc68-4087-8dd0-8890d6fb5a64")

    print(repo.list(status="doing"))

    repo2 = JsonRepository()
    todo = repo.get("f91a5a80-dc68-4087-8dd0-8890d6fb5a64")
    todo.status = Status.doing
    repo2.update(todo, todo.id)



    repo.delete("ff0733b1-033e-4a2f-a25c-cddf8be9cb03")