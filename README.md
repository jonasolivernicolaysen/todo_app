# Todo App (Python)

A simple todo application built with Python. It uses clean domain models, the repository pattern, and supports persistence in memory or in a JSON file.

## Features

Domain model: Todos with unique UUIDs, creation date, due date, status (todo, doing, done), and tags.

Repositories:

InMemoryRepository – stores todos in memory.

JsonRepository – saves todos in json_files/JSONRepo.json.

CRUD operations: Create, Get, Update, Delete, and List todos.

Filters: List todos by status, tag, or text query.

Safe design: Unique IDs, defensive JSON loading, optional returns when items aren’t found.
