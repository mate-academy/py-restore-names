import pytest

from app.restore_names import restore_names


@pytest.fixture
def users() -> list:
    return [
        {"firstName": None, "lastName": "Holy", "fullName": "Jack Holy"},
        {"firstName": None, "lastName": "Adams", "fullName": "Mike Adams"},
    ]


def test_restores_first_names(users: list) -> None:
    restore_names(users)
    assert users[0]["firstName"] == "Jack"
    assert users[1]["firstName"] == "Mike"


def test_keeps_other_fields(users: list) -> None:
    restore_names(users)
    assert users[0]["lastName"] == "Holy"
    assert users[0]["fullName"] == "Jack Holy"


def test_empty_list() -> None:
    users = []
    restore_names(users)
    assert users == []
