import pytest
from datetime import datetime, timedelta

from .domain import Todo, Status
from .InMemoryRepository import InMemoryRepository


@pytest.fixture
def repo():
    return InMemoryRepository()


def make_todo(name="task", days=1, status=Status.todo, tags=()):
    t = Todo(name, datetime.now() + timedelta(days=days))
    t.status = status
    if tags:
        t.tags = tuple(tags)
    return t


def test_create_and_get(repo):
    t = make_todo("alpha")
    repo.create(t)
    got = repo.get(t.id)
    assert got is t
    assert got.name == "alpha"


def test_create_duplicate_raises(repo):
    t = make_todo("dup")
    repo.create(t)
    with pytest.raises(ValueError, match="already exists"):
        repo.create(t)


def test_update_existing(repo):
    t = make_todo("before")
    repo.create(t)
    t.name = "after"
    repo.update(t)
    assert repo.get(t.id).name == "after"


def test_update_missing_raises(repo):
    t = make_todo("missing")
    with pytest.raises(ValueError, match="doesn't exist"):
        repo.update(t)


def test_delete(repo):
    t = make_todo("gone")
    repo.create(t)
    assert repo.delete(t.id) is True
    assert repo.get(t.id) is None
    # deleting again should return False (not found)
    assert repo.delete(t.id) is False


def test_list_all(repo):
    a, b = make_todo("a"), make_todo("b")
    repo.create(a); repo.create(b)
    items = list(repo.list())
    assert [i.name for i in items] == ["a", "b"]


def test_list_by_status(repo):
    a = make_todo("todo-1", status=Status.todo)
    b = make_todo("doing-1", status=Status.doing)
    c = make_todo("done-1", status=Status.done)
    for t in (a, b, c): repo.create(t)
    got = list(repo.list(status=Status.doing))
    assert [t.name for t in got] == ["doing-1"]


def test_list_by_tag(repo):
    a = make_todo("x", tags=["work"])
    b = make_todo("y", tags=["home"])
    c = make_todo("z", tags=["work", "urgent"])
    for t in (a, b, c): repo.create(t)
    got = list(repo.list(tag="work"))
    assert {t.name for t in got} == {"x", "z"}


def test_list_by_query_case_insensitive(repo):
    a = make_todo("Pay Bills")
    b = make_todo("buy milk")
    repo.create(a); repo.create(b)
    got = list(repo.list(q="bill"))
    assert [t.name for t in got] == ["Pay Bills"]


def test_list_combined_filters(repo):
    a = make_todo("Submit report", status=Status.todo,  tags=["work"])
    b = make_todo("Report bug",    status=Status.done,  tags=["work"])
    c = make_todo("Report leak",   status=Status.todo,  tags=["home"])
    for t in (a, b, c): repo.create(t)

    got = list(repo.list(status=Status.todo, tag="work", q="report"))
    assert [t.name for t in got] == ["Submit report"]
