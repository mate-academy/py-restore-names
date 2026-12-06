from typing import Any

import pytest

from app.restore_names import restore_names


@pytest.mark.parametrize(
    "users, expected",
    [
        ([], []),
        (
            [{"first_name": None, "full_name": "Jack Holy"}],
            [{"first_name": "Jack", "full_name": "Jack Holy"}],
        ),
        (
            [{"full_name": "Mike Adams"}],
            [{"first_name": "Mike", "full_name": "Mike Adams"}],
        ),
        (
            [{"first_name": "Johnny", "full_name": "John Smith"}],
            [{"first_name": "Johnny", "full_name": "John Smith"}],
        ),
        (
            [{"first_name": "", "full_name": "John Smith"}],
            [{"first_name": "", "full_name": "John Smith"}],
        ),
        (
            [{"first_name": None, "full_name": "Mary Jane Watson"}],
            [{"first_name": "Mary", "full_name": "Mary Jane Watson"}],
        ),
        (
            [{"first_name": None, "full_name": "Madonna"}],
            [{"first_name": "Madonna", "full_name": "Madonna"}],
        ),
        (
            [
                {"first_name": None, "full_name": "Jack Holy"},
                {"full_name": "Mike Adams"},
                {"first_name": "Anna", "full_name": "Anna Lee"},
            ],
            [
                {"first_name": "Jack", "full_name": "Jack Holy"},
                {"first_name": "Mike", "full_name": "Mike Adams"},
                {"first_name": "Anna", "full_name": "Anna Lee"},
            ],
        ),
    ],
)
def test_should_restore_only_missing_first_names(
    users: list[dict],
    expected: list[dict],
) -> None:
    restore_names(users)

    assert users == expected


def test_should_restore_names_from_readme_example() -> None:
    users = [
        {
            "first_name": None,
            "last_name": "Holy",
            "full_name": "Jack Holy",
        },
        {
            "last_name": "Adams",
            "full_name": "Mike Adams",
        },
    ]

    restore_names(users)

    assert users == [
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
    ]


def test_should_change_given_users_and_return_nothing() -> None:
    users = [{"first_name": None, "full_name": "Jack Holy"}]

    assert restore_names(users) is None
    assert users == [{"first_name": "Jack", "full_name": "Jack Holy"}]


def test_should_restore_names_for_large_number_of_users() -> None:
    users = [
        {"first_name": None, "full_name": f"Name{number} Surname"}
        for number in range(100000)
    ]

    restore_names(users)

    assert all(
        user["first_name"] == f"Name{number}"
        for number, user in enumerate(users)
    )


@pytest.mark.parametrize(
    "users",
    [
        [{"first_name": None}],
        [{}],
    ],
)
def test_should_raise_key_error_when_full_name_is_missing(
    users: list[dict],
) -> None:
    with pytest.raises(KeyError):
        restore_names(users)


@pytest.mark.parametrize(
    "users",
    [None, 5, [None], [5], ["abc"]],
)
def test_should_raise_type_error_for_incorrect_types(users: Any) -> None:
    with pytest.raises(TypeError):
        restore_names(users)
