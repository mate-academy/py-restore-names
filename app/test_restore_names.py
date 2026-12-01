import pytest
from app.restore_names import restore_names


@pytest.mark.parametrize(
    "users, expected",
    [
        (
            [
                {
                    "last_name": "Adams",
                    "full_name": "Mike Adams"
                },
                {
                    "first_name": None,
                    "last_name": "Holly",
                    "full_name": "Jack Holly"
                },
                {
                    "first_name": "Travis",
                    "last_name": "Scott",
                    "full_name": "Travis Scott"
                }
            ],
            [
                {
                    "first_name": "Mike",
                    "last_name": "Adams",
                    "full_name": "Mike Adams"
                },
                {
                    "first_name": "Jack",
                    "last_name": "Holly",
                    "full_name": "Jack Holly"
                },
                {
                    "first_name": "Travis",
                    "last_name": "Scott",
                    "full_name": "Travis Scott"
                }
            ]
        ),
        (
            [],
            []
        )
    ]
)
def test_if_the_function_works_correctly(users: list, expected: list) -> None:
    restore_names(users)
    assert users == expected
