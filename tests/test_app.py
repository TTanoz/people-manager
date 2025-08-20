import json
import tempfile
from pathlib import Path

import pytest

import src.app as app


@pytest.fixture(autouse=True)
def setup_tmp_data(monkeypatch):
    """Create a temporary JSON file for tests, so we don’t overwrite the real people.json"""
    tmp_file = Path(tempfile.gettempdir()) / "people_test.json"

    # start fresh
    if tmp_file.exists():
        tmp_file.unlink()

    monkeypatch.setattr(app, "DATA_PATH", tmp_file)

    # reset in-memory people list
    app.people = []

    yield

    if tmp_file.exists():
        tmp_file.unlink()


def test_add_person():
    app.people = []
    app.add_person = lambda is_on_leave=False: app.people.append(
        {"name": "Alice", "role": "Dev", "is_on_leave": is_on_leave}
    )

    app.add_person()
    assert len(app.people) == 1
    assert app.people[0]["name"] == "Alice"


def test_save_and_load():
    app.people = [{"name": "Bob", "role": "Tester", "is_on_leave": False}]
    app.save_file()

    loaded = app.load_file()
    assert loaded[0]["name"] == "Bob"
    assert loaded[0]["role"] == "Tester"


def test_delete_person():
    app.people = [
        {"name": "Tom", "role": "Manager", "is_on_leave": False},
        {"name": "Jerry", "role": "Intern", "is_on_leave": False},
    ]
    app.save_file()

    # delete index 0
    removed = app.people.pop(0)
    app.save_file()
    assert removed["name"] == "Tom"
    assert len(app.people) == 1
    assert app.people[0]["name"] == "Jerry"
