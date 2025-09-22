import uuid
from datetime import datetime
from enum import Enum
from typing import Optional, Tuple

class Todo():
    def __init__(self, name: str, due_date: Optional[datetime] | None) -> None:
        self.id = str(uuid.uuid4())
        self.name = name
        self.created_at = datetime.now().strftime("%Y-%m-%d %H:%M")
        self.due_date: Optional[datetime] = due_date
        self.status = Status.todo
        self.tags: Tuple[str, ...] = tuple()
    
    def __repr__(self) -> str:
        return f"{self.id}, {self.name}, {self.created_at}, {self.due_date}"


class Status(str, Enum):
    todo = "todo"
    doing = "doing"
    done = "done"
    
if __name__ == "__main__":
    mytodo = Todo("jonas-sin-todo", datetime(2025, 9, 24))
    print(mytodo)