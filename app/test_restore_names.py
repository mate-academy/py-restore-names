import pytest

from app.restore_names import restore_names


@pytest.mark.parametrize("first_name_fields", [{}, {"first_name": None}])
def test_restores_first_name(first_name_fields: dict) -> None:
    user = {"last_name": "Holy", "full_name": "Jack Holy", **first_name_fields}

    assert restore_names([user]) is None
    assert user == {
        "first_name": "Jack",
        "last_name": "Holy",
        "full_name": "Jack Holy",
    }


@pytest.mark.parametrize("first_name", ["James", ""])
def test_preserves_existing_first_name(first_name: str) -> None:
    user = {"first_name": first_name, "full_name": "Jack Holy"}

    restore_names([user])

    assert user == {"first_name": first_name, "full_name": "Jack Holy"}
