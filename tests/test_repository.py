import pytest
from todo_app.domain import Todo, Status
from todo_app.InMemoryRepository import InMemoryRepository
# from todo_app.repo_json import JsonRepository  # add later

# ---------- repo factories (parametrized later) ----------

def make_inmemory():
    return InMemoryRepository()

# def make_json(tmp_path):
#     return JsonRepository(tmp_path / "todos.json")

# ---------- parametrized fixture ----------

@pytest.fixture(params=["inmemory"])  # add "json" later
def repo(request, tmp_path):
    if request.param == "inmemory":
        return make_inmemory()
    # elif request.param == "json":
    #     return make_json(tmp_path)
    raise RuntimeError("Unknown repo param")

# ---------- helpers ----------

def new_todo(name="Write tests", due=None) -> Todo:
    t = Todo(name=name, due_date=due)
    t.status = Status.todo
    t.tags = tuple()
    return t

# ---------- contract tests ----------

def test_create_and_get(repo):
    t = new_todo()
    repo.create(t)
    got = repo.get(t.id)
    assert got is not None
    assert got.id == t.id
    assert got.name == t.name

def test_create_duplicate_id_raises(repo):
    t = new_todo()
    repo.create(t)
    with pytest.raises(ValueError):
        repo.create(t)  # same id

def test_update_replaces_existing(repo):
    t = new_todo("v1")
    repo.create(t)
    t.name = "v2"
    repo.update(t)
    got = repo.get(t.id)
    assert got is not None and got.name == "v2"

def test_update_missing_raises(repo):
    t = new_todo()
    with pytest.raises((KeyError, ValueError)):  # whichever you chose
        repo.update(t)

def test_delete(repo):
    t = new_todo()
    repo.create(t)
    assert repo.delete(t.id) is True
    assert repo.get(t.id) is None
    assert repo.delete(t.id) is False  # deleting again returns False

def test_list_all(repo):
    a = new_todo("A")
    b = new_todo("B")
    repo.create(a); repo.create(b)
    items = list(repo.list())
    ids = {x.id for x in items}
    assert {a.id, b.id} <= ids

def test_list_by_status(repo):
    a = new_todo("A"); b = new_todo("B")
    b.status = Status.doing
    repo.create(a); repo.create(b)
    doing = repo.list(status=Status.doing)
    ids = {x.id for x in doing}
    assert ids == {b.id}

def test_list_by_query(repo):
    a = new_todo("Write milk"); b = new_todo("Clean room")
    repo.create(a); repo.create(b)
    hits = repo.list(q="milk")
    ids = {x.id for x in hits}
    assert ids == {a.id}

def test_list_by_tag(repo):
    a = new_todo("A"); a.tags = ("dev",)
    b = new_todo("B"); b.tags = ("home",)
    repo.create(a); repo.create(b)
    hits = repo.list(tag="dev")
    ids = {x.id for x in hits}
    assert ids == {a.id}
