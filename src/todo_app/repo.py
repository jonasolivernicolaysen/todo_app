from domain import Todo, Status
from typing import Protocol, Optional, Iterable
from collections import OrderedDict

class ToDoRepository(Protocol):  
    def create(self, todo: Todo) -> None: ...
    def get(self, todo_id: str) -> Optional[Todo]: ...
    def update(self, todo: Todo) -> None: ...
    def delete(self, todo_id: str) -> bool: ...
    def list(
        self,
            *,
            status: Optional[Status] = None,
            tag: Optional[str] = None,
            q: Optional[str] = None
        ) -> Iterable[Todo]: ...


class InMemoryRepository(ToDoRepository):
    def __init__(self) -> None:
        self._items: OrderedDict[str, Todo] = OrderedDict()

    def create(self, todo: Todo) -> None:
        if todo.id in self._items:
            raise ValueError("todo already exists")
        self._items[todo.id] = todo
    
    def get(self, todo_id: str):
        return self._items.get(todo_id)
    
    def update(self, todo: Todo):
        if not todo.id in self._items:
            raise ValueError("todo doesn't exist")
        self._items[todo.id] = todo

    def delete(self, todo_id: str):
        return self._items.pop(todo_id, None) is not None
    
    def list(
        self,
            *,
            status: Optional[Status] = None,
            tag: Optional[str] = None,
            q: Optional[str] = None
        ) -> Iterable[Todo]: 
        items: Iterable[Todo] = self._items.values()

        if status is not None:
            items = (t for t in items if getattr(t, "status", None) == status)

        if tag is not None:
            items = (t for t in items if tag in getattr(t, "tags", ()))

        if q is not None:
            needle = q.casefold()
            items = (t for t in items if needle in getattr(t, "name", "").casefold())

        return list(items)