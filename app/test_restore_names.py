import pytest
from app.restore_names import restore_names


def test_restore_name_when_first_name_is_none() -> None:
    users = [{"first_name": None, "full_name": "Jack Holy"}]
    result = restore_names(users)
    assert users[0]["first_name"] == "Jack"
    assert result is None


def test_restore_name_when_first_name_is_missing() -> None:
    users = [{"full_name": "Jack Holy"}]
    result = restore_names(users)
    assert users[0]["first_name"] == "Jack"
    assert result is None
