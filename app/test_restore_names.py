import pytest
from app.restore_names import restore_names


@pytest.mark.parametrize(
    "user,expected_first_name",
    [
        ({"last_name": "Holy", "full_name": "Jack Holy"}, "Jack"),
        (
            {
                "first_name": None,
                "last_name": "Adams",
                "full_name": "Mike Adams",
            },
            "Mike",
        ),
        (
            {
                "first_name": "Nick",
                "last_name": "Smith",
                "full_name": "Michael Smith",
            },
            "Nick",
        ),
        ({"full_name": "Mary Jane Watson"}, "Mary"),
    ],
    ids=[
        "missing first_name is restored",
        "None first_name is restored",
        "existing first_name is kept",
        "only the first word of full_name is used",
    ],
)
def test_restore_first_name(user: dict, expected_first_name: str) -> None:
    users = [user]
    restore_names(users)
    assert users[0]["first_name"] == expected_first_name


def test_should_restore_names_for_all_users() -> None:
    users = [
        {"full_name": "Jack Holy"},
        {"first_name": None, "full_name": "Mike Adams"},
        {"first_name": "Nick", "full_name": "Michael Smith"},
    ]
    restore_names(users)
    assert [user["first_name"] for user in users] == [
        "Jack",
        "Mike",
        "Nick",
    ]


def test_should_not_change_other_fields() -> None:
    users = [{"last_name": "Holy", "full_name": "Jack Holy"}]
    restore_names(users)
    assert users[0]["last_name"] == "Holy"
    assert users[0]["full_name"] == "Jack Holy"


def test_should_work_with_empty_list() -> None:
    users = []
    restore_names(users)
    assert users == []


def test_should_return_none() -> None:
    assert restore_names([{"full_name": "Jack Holy"}]) is None
