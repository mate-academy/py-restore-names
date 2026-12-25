import pytest
from app import restore_names


# Test 1
@pytest.mark.parametrize(
    "users, expected",
    [
        ({"full_name": "John Smith"}, "John"),
        ({"first_name": None, "full_name": "John Smith"}, "John"),
        ({"first_name": "", "full_name": "John Smith"}, ""),
        ({"first_name": "Jack", "full_name": "John Smith"}, "Jack"),
    ],
    ids=[
        "first_name_key",
        "first_name_is_None",
        "first_name_empty",
        "exists_first_name",
    ],
)
def test_return_list_of_users(users: dict, expected: str) -> None:
    users = users.copy()
    restore_names.restore_names([users])
    assert users["first_name"] == expected

    # test 2


@pytest.mark.parametrize(
    "users, expected",
    [
        ([], []),
        (
            [
                {"full_name": "John Smith"},
                {"full_name": "Anna Brown"},
                {"full_name": "Tom White"},
            ],
            [
                {"full_name": "John Smith", "first_name": "John"},
                {"full_name": "Anna Brown", "first_name": "Anna"},
                {"full_name": "Tom White", "first_name": "Tom"},
            ],
        ),
        (
            [
                {"full_name": "John Smith", "first_name": None},
                {"full_name": "Anna Brown", "first_name": None},
                {"full_name": "Tom White", "first_name": None},
            ],
            [
                {"full_name": "John Smith", "first_name": "John"},
                {"full_name": "Anna Brown", "first_name": "Anna"},
                {"full_name": "Tom White", "first_name": "Tom"},
            ],
        ),
        (
            [
                {"full_name": "John Smith"},
                {"full_name": "John Smith", "first_name": None},
                {"full_name": "Tom White", "first_name": ""},
                {"full_name": "Robert Black", "first_name": "Bob"},
            ],
            [
                {"full_name": "John Smith", "first_name": "John"},
                {"full_name": "John Smith", "first_name": "John"},
                {"full_name": "Tom White", "first_name": ""},
                {"full_name": "Robert Black", "first_name": "Bob"},
            ],
        ),
    ],
    ids=[
        "empty_list",
        "only_first_names",
        "all_first_names_are_none",
        "mixed_first_names",
    ],
)
def test_restore_different__users(
    users: list[dict], expected: list[dict]
) -> None:
    users = [user.copy() for user in users]
    restore_names.restore_names(users)
    assert users == expected
