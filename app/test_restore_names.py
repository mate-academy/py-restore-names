import pytest

from app.restore_names import restore_names


@pytest.fixture
def users() -> list:
    return [
        {"first_name": None, "full_name": "Jack Holy"},
        {"full_name": "Mike Adams"},
        {"first_name": "Anna", "full_name": "Anna Smith"},
    ]


def test_restores_first_names(users: list) -> None:
    restore_names(users)
    assert users[0]["first_name"] == "Jack"
    assert users[1]["first_name"] == "Mike"


def test_keeps_existing_first_name(users: list) -> None:
    restore_names(users)
    assert users[2]["first_name"] == "Anna"


def test_empty_list() -> None:
    users = []
    restore_names(users)
    assert users == []
