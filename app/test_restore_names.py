import pytest
from app.restore_names import restore_names


@pytest.fixture
def users_missing_names():
    return [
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


def test_restore_names_returns_none(users_missing_names):
    assert restore_names(users_missing_names) is None


def test_should_restore_first_name_when_it_is_none():
    users = [
        {"first_name": None, "last_name": "Holy", "full_name": "Jack Holy"},
    ]
    restore_names(users)
    assert users[0]["first_name"] == "Jack"


def test_should_restore_first_name_when_key_is_missing():
    users = [
        {"last_name": "Adams", "full_name": "Mike Adams"},
    ]
    restore_names(users)
    assert users[0]["first_name"] == "Mike"


def test_should_restore_all_users_in_list(users_missing_names):
    restore_names(users_missing_names)
    assert users_missing_names == [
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


def test_should_not_change_existing_first_name():
    users = [
        {
            "first_name": "Jack",
            "last_name": "Holy",
            "full_name": "Jack Holy"
        },
    ]
    restore_names(users)
    assert users[0]["first_name"] == "Jack"


def test_should_not_overwrite_first_name_that_differs_from_full_name():
    users = [
        {
            "first_name": "Johnny",
            "last_name": "Holy",
            "full_name": "Jack Holy"
        },
    ]
    restore_names(users)
    assert users[0]["first_name"] == "Johnny"


def test_should_only_restore_users_without_first_name():
    users = [
        {"first_name": "Ann", "last_name": "Lee", "full_name": "Ann Lee"},
        {"first_name": None, "last_name": "Holy", "full_name": "Jack Holy"},
        {"last_name": "Adams", "full_name": "Mike Adams"},
    ]
    restore_names(users)
    assert [user["first_name"] for user in users] == ["Ann", "Jack", "Mike"]


def test_should_not_change_other_fields():
    users = [
        {"first_name": None, "last_name": "Holy", "full_name": "Jack Holy"},
    ]
    restore_names(users)
    assert users[0]["last_name"] == "Holy"
    assert users[0]["full_name"] == "Jack Holy"


def test_should_handle_empty_list():
    users = []
    restore_names(users)
    assert users == []


def test_should_take_only_first_word_of_full_name():
    users = [
        {
            "first_name": None,
            "last_name": "Van Dyke",
            "full_name": "Dick Van Dyke",
        },
    ]
    restore_names(users)
    assert users[0]["first_name"] == "Dick"


def test_should_modify_users_in_place():
    user = {"first_name": None, "last_name": "Holy", "full_name": "Jack Holy"}
    users = [user]
    restore_names(users)
    assert users[0] is user
    assert user["first_name"] == "Jack"
