import pytest

from app.restore_names import restore_names


@pytest.mark.parametrize(
    "user, expected",
    [
        (
            {"first_name": None, "last_name": "Holy",
             "full_name": "Jack Holy"},
            {"first_name": "Jack", "last_name": "Holy",
             "full_name": "Jack Holy"},
        ),
        (
            {"last_name": "Adams", "full_name": "Mike Adams"},
            {"first_name": "Mike", "last_name": "Adams",
             "full_name": "Mike Adams"},
        ),
        (
            {"first_name": "Anna", "last_name": "Lee",
             "full_name": "Anna Lee"},
            {"first_name": "Anna", "last_name": "Lee",
             "full_name": "Anna Lee"},
        ),
    ],
)
def test_should_restore_first_name(user: dict, expected: dict) -> None:
    users = [user]
    restore_names(users)
    assert users == [expected]
