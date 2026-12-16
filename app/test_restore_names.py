from collections import UserDict

import pytest

from app.restore_names import restore_names


@pytest.mark.parametrize(
    ("initial_users", "expected_users"),
    [
        (
            [
                {
                    "first_name": None,
                    "last_name": "Holy",
                    "full_name": "Jack Holy",
                }
            ],
            [
                {
                    "first_name": "Jack",
                    "last_name": "Holy",
                    "full_name": "Jack Holy",
                }
            ],
        ),
        (
            [
                {
                    "last_name": "Adams",
                    "full_name": "Mike Adams",
                }
            ],
            [
                {
                    "first_name": "Mike",
                    "last_name": "Adams",
                    "full_name": "Mike Adams",
                }
            ],
        ),
        (
            [
                {
                    "first_name": "Alice",
                    "last_name": "Smith",
                    "full_name": "Alicia Smith",
                }
            ],
            [
                {
                    "first_name": "Alice",
                    "last_name": "Smith",
                    "full_name": "Alicia Smith",
                }
            ],
        ),
        ([], []),
    ],
)
def test_restore_names(initial_users: list[UserDict]
                       , expected_users: list[UserDict]) -> None:
    result = restore_names(initial_users)

    assert result is None
    assert initial_users == expected_users
