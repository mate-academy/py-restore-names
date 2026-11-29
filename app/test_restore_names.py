import pytest

from app.restore_names import restore_names


@pytest.fixture
def create_users() -> list[dict]:
    return [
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


@pytest.mark.parametrize(
    "is_first_name_none, is_first_name_exists",
    [
        (True, False),
        (True, True),
        (False, True),
    ],
)
def test_restore_names(
    create_users: list[dict],
    is_first_name_none: bool,
    is_first_name_exists: bool,
) -> None:
    users = create_users

    if is_first_name_none:
        for user in users:
            user["first_name"] = None

    if not is_first_name_exists:
        for user in users:
            del user["first_name"]

    assert restore_names(users) is None
    assert users[0]["first_name"] == "Jack"
    assert users[1]["first_name"] == "Mike"
