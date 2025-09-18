import uuid
from datetime import datetime

class Todo():
    def __init__(self, name, due_date) -> None:
        self.name = name
        self.due_date = due_date
        self.id = uuid.uuid4()
        self.timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")

        