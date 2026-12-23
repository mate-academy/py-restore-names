import pytest

from app.restore_names import restore_names


@pytest.mark.parametrize("initial", [{}, {"first_name": None}])
def test_restore_missing_or_none_first_name(initial: dict) -> None:
    user = {"full_name": "Jack Holy", "last_name": "Holy", **initial}
    assert restore_names([user]) is None
    assert user == {
        "first_name": "Jack",
        "last_name": "Holy",
        "full_name": "Jack Holy",
    }


def test_restore_multiple_users_and_keep_existing_names() -> None:
    users = [
        {"first_name": None, "full_name": "Jack Holy"},
        {"first_name": "Liz", "full_name": "Elizabeth Beck"},
        {"full_name": "Mike Adams"},
        {"first_name": "", "full_name": "Jo Green"},
    ]
    restore_names(users)
    names = [user["first_name"] for user in users]
    assert names == ["Jack", "Liz", "Mike", ""]


def test_empty_list_remains_empty() -> None:
    users = []
    assert restore_names(users) is None
    assert users == []
