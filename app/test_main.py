import pytest

from app.restore_names import restore_names


def test_restore_names_when_first_name_is_none() -> None:
    users = [
        {
            "first_name": None,
            "last_name": "Holy",
            "full_name": "Jack Holy",
        },
    ]

    restore_names(users)

    assert users[0]["first_name"] == "Jack"


def test_restore_names_when_first_name_is_missing() -> None:
    users = [
        {
            "last_name": "Adams",
            "full_name": "Mike Adams",
        },
    ]

    restore_names(users)

    assert users[0]["first_name"] == "Mike"


def test_restore_names_when_first_name_already_exists() -> None:
    users = [
        {
            "first_name": "John",
            "last_name": "Smith",
            "full_name": "John Smith",
        },
    ]

    restore_names(users)

    assert users[0]["first_name"] == "John"


def test_restore_names_for_multiple_users() -> None:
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
        {
            "first_name": "Sarah",
            "last_name": "Brown",
            "full_name": "Sarah Brown",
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
        {
            "first_name": "Sarah",
            "last_name": "Brown",
            "full_name": "Sarah Brown",
        },
    ]


def test_restore_names_with_multiple_words_in_full_name() -> None:
    users = [
        {
            "first_name": None,
            "last_name": "Van Helsing",
            "full_name": "Abraham Van Helsing",
        },
    ]

    restore_names(users)

    assert users[0]["first_name"] == "Abraham"


def test_restore_names_with_empty_list() -> None:
    users = []

    result = restore_names(users)

    assert users == []
    assert result is None


def test_restore_names_returns_none() -> None:
    users = [
        {
            "first_name": None,
            "last_name": "Holy",
            "full_name": "Jack Holy",
        },
    ]

    result = restore_names(users)

    assert result is None
