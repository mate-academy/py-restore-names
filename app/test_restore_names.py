import pytest

from app.restore_names import restore_names


@pytest.mark.parametrize(
    "users,restored_users",
    [
        pytest.param(
            [
                {
                    "first_name": None,
                    "last_name": "Holy",
                    "full_name": "Jack Holy",
                },
            ],
            [
                {
                    "first_name": "Jack",
                    "last_name": "Holy",
                    "full_name": "Jack Holy",
                },
            ],
            id="first name is None"
        ),
        pytest.param(
            [
                {
                    "last_name": "Adams",
                    "full_name": "Mike Adams",
                },
            ],
            [
                {
                    "first_name": "Mike",
                    "last_name": "Adams",
                    "full_name": "Mike Adams",
                },
            ],
            id="first name is missing"
        ),
        pytest.param(
            [
                {
                    "first_name": "Kate",
                    "last_name": "Smith",
                    "full_name": "Katherine Smith",
                },
            ],
            [
                {
                    "first_name": "Kate",
                    "last_name": "Smith",
                    "full_name": "Katherine Smith",
                },
            ],
            id="existing first name should not be changed"
        ),
        pytest.param([], [], id="empty list of users"),
    ]
)
def test_should_restore_first_names(
        users: list,
        restored_users: list
) -> None:
    restore_names(users)

    assert users == restored_users


def test_should_not_return_anything() -> None:
    assert restore_names([{"full_name": "Jack Holy"}]) is None
