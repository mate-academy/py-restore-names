import pytest

from app.restore_names import restore_names


@pytest.mark.parametrize(
    "user,expected_first_name",
    [
        pytest.param(
            {
                "first_name": None,
                "last_name": "Holy",
                "full_name": "Jack Holy",
            },
            "Jack",
            id="first_name is None",
        ),
        pytest.param(
            {
                "last_name": "Adams",
                "full_name": "Mike Adams",
            },
            "Mike",
            id="first_name is missing",
        ),
        pytest.param(
            {
                "first_name": "Bob",
                "last_name": "Smith",
                "full_name": "Robert Smith",
            },
            "Bob",
            id="existing first_name is not overwritten",
        ),
    ],
)
def test_restore_names(user: dict, expected_first_name: str) -> None:
    expected_user = {**user, "first_name": expected_first_name}
    users = [user]

    result = restore_names(users)

    assert result is None
    assert users == [expected_user]


def test_restore_names_for_every_user_in_list() -> None:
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

    assert [user["first_name"] for user in users] == ["Jack", "Mike"]
