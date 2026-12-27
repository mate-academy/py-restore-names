import pytest

from app.restore_names import restore_names


@pytest.mark.parametrize(
    "users, expected",
    [
        (
            [],
            [],
        ),
        (
            [{"first_name": None, "full_name": "Jack Holy"}],
            [{"first_name": "Jack", "full_name": "Jack Holy"}],
        ),
        (
            [{"full_name": "Mike Adams"}],
            [{"first_name": "Mike", "full_name": "Mike Adams"}],
        ),
        (
            [{"first_name": "John", "full_name": "Jack Holy"}],
            [{"first_name": "John", "full_name": "Jack Holy"}],
        ),
        (
            [{"first_name": "", "full_name": "Jack Holy"}],
            [{"first_name": "", "full_name": "Jack Holy"}],
        ),
        (
            [
                {
                    "first_name": None,
                    "last_name": "Holy",
                    "full_name": "Jack Holy",
                },
                {
                    "last_name": "Adams",
                    "full_name": "Mike Adams",
                },
                {
                    "first_name": "Alice",
                    "last_name": "Smith",
                    "full_name": "Alice Smith",
                },
            ],
            [
                {
                    "first_name": "Jack",
                    "last_name": "Holy",
                    "full_name": "Jack Holy",
                },
                {
                    "first_name": "Mike",
                    "last_name": "Adams",
                    "full_name": "Mike Adams",
                },
                {
                    "first_name": "Alice",
                    "last_name": "Smith",
                    "full_name": "Alice Smith",
                },
            ],
        ),
    ],
)
def test_restore_names(users: list, expected: list) -> None:
    result = restore_names(users)

    assert users == expected
    assert result is None
