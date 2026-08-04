import todo


def test_add_and_list(tmp_path, monkeypatch):
    monkeypatch.setattr(todo, "DATA_FILE", str(tmp_path / "todos.json"))
    todo.add_task("write code")
    tasks = todo.load_todos()
    assert len(tasks) == 1
    assert tasks[0]["title"] == "write code"
    assert tasks[0]["done"] is False


def test_complete_task(tmp_path, monkeypatch):
    monkeypatch.setattr(todo, "DATA_FILE", str(tmp_path / "todos.json"))
    todo.add_task("test")
    todo.complete_task(1)
    assert todo.load_todos()[0]["done"] is True


def test_complete_missing_task(tmp_path, monkeypatch):
    monkeypatch.setattr(todo, "DATA_FILE", str(tmp_path / "todos.json"))
    todo.add_task("test")
    todo.complete_task(99)
    assert len(todo.load_todos()) == 1


def test_remove_task(tmp_path, monkeypatch):
    monkeypatch.setattr(todo, "DATA_FILE", str(tmp_path / "todos.json"))
    todo.add_task("one")
    todo.add_task("two")
    todo.remove_task(1)
    tasks = todo.load_todos()
    assert len(tasks) == 1
    assert tasks[0]["title"] == "two"


def test_remove_missing_task(tmp_path, monkeypatch):
    monkeypatch.setattr(todo, "DATA_FILE", str(tmp_path / "todos.json"))
    todo.add_task("one")
    todo.remove_task(99)
    assert len(todo.load_todos()) == 1
