import pytest

from app.restore_names import restore_names


@pytest.mark.parametrize(
    "user,expected_name",
    [
        (
            {
                "first_name": None,
                "last_name": "Holy",
                "full_name": "Jack Holy",
            },
            "Jack",
        ),
        (
            {
                "last_name": "Adams",
                "full_name": "Mike Adams",
            },
            "Mike",
        ),
        (
            {
                "first_name": "Sam",
                "last_name": "Lee",
                "full_name": "Samuel Lee",
            },
            "Sam",
        ),
    ],
)
def test_restore_single_user(
    user: dict[str, str | None], expected_name: str
) -> None:
    expected = {**user, "first_name": expected_name}
    users = [user]

    assert restore_names(users) is None
    assert users == [expected]


def test_restore_multiple_users() -> None:
    users = [
        {
            "first_name": "Emma",
            "last_name": "Brown",
            "full_name": "Emma Brown",
        },
        {
            "last_name": "Smith",
            "full_name": "John Smith",
        },
        {
            "first_name": None,
            "last_name": "Jones",
            "full_name": "Anna Jones",
        },
    ]

    assert restore_names(users) is None

    assert users == [
        {
            "first_name": "Emma",
            "last_name": "Brown",
            "full_name": "Emma Brown",
        },
        {
            "first_name": "John",
            "last_name": "Smith",
            "full_name": "John Smith",
        },
        {
            "first_name": "Anna",
            "last_name": "Jones",
            "full_name": "Anna Jones",
        },
    ]


def test_restore_empty_users() -> None:
    users = []

    assert restore_names(users) is None
    assert users == []


def test_preserve_empty_first_name() -> None:
    users = [
        {
            "first_name": "",
            "last_name": "Smith",
            "full_name": "John Smith",
        },
    ]

    restore_names(users)

    assert users[0]["first_name"] == ""
