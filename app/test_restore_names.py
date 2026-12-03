import pytest

from app.restore_names import restore_names


def test_should_set_first_name_when_it_is_none() -> None:
    users = [
        {"first_name": None, "last_name": "Holy", "full_name": "Jack Holy"},
    ]

    restore_names(users)

    assert users[0]["first_name"] == "Jack"


def test_should_set_first_name_when_key_is_missing() -> None:
    users = [{"last_name": "Adams", "full_name": "Mike Adams"}]

    restore_names(users)

    assert users[0]["first_name"] == "Mike"


def test_should_restore_names_for_task_example() -> None:
    users = [
        {"first_name": None, "last_name": "Holy", "full_name": "Jack Holy"},
        {"last_name": "Adams", "full_name": "Mike Adams"},
    ]

    restore_names(users)

    assert users == [
        {"first_name": "Jack", "last_name": "Holy", "full_name": "Jack Holy"},
        {
            "first_name": "Mike",
            "last_name": "Adams",
            "full_name": "Mike Adams",
        },
    ]


def test_should_not_change_first_name_when_it_already_exists() -> None:
    users = [
        {"first_name": "Ann", "last_name": "Lee", "full_name": "Anna Lee"},
    ]

    restore_names(users)

    assert users[0]["first_name"] == "Ann"


def test_should_not_change_first_name_when_it_is_empty_string() -> None:
    users = [{"first_name": "", "last_name": "Lee", "full_name": "Anna Lee"}]

    restore_names(users)

    assert users[0]["first_name"] == ""


def test_should_use_only_first_word_of_full_name() -> None:
    users = [{"last_name": "Watson", "full_name": "Mary Jane Watson"}]

    restore_names(users)

    assert users[0]["first_name"] == "Mary"


def test_should_use_full_name_when_it_has_one_word() -> None:
    users = [{"last_name": "Cher", "full_name": "Cher"}]

    restore_names(users)

    assert users[0]["first_name"] == "Cher"


def test_should_restore_only_users_without_first_name() -> None:
    users = [
        {"first_name": "Ann", "last_name": "Lee", "full_name": "Anna Lee"},
        {"first_name": None, "last_name": "Holy", "full_name": "Jack Holy"},
        {"last_name": "Adams", "full_name": "Mike Adams"},
    ]

    restore_names(users)

    assert [user["first_name"] for user in users] == ["Ann", "Jack", "Mike"]


def test_should_not_change_other_fields() -> None:
    users = [{"last_name": "Adams", "full_name": "Mike Adams"}]

    restore_names(users)

    assert users[0]["last_name"] == "Adams"
    assert users[0]["full_name"] == "Mike Adams"


def test_should_modify_list_in_place_and_return_none() -> None:
    users = [{"last_name": "Adams", "full_name": "Mike Adams"}]

    result = restore_names(users)

    assert result is None
    assert users[0]["first_name"] == "Mike"


def test_should_do_nothing_when_users_list_is_empty() -> None:
    users = []

    restore_names(users)

    assert users == []


def test_should_restore_names_for_many_users() -> None:
    users = [
        {"last_name": f"Last{number}", "full_name": f"First{number} Last"}
        for number in range(1000)
    ]

    restore_names(users)

    assert all(
        user["first_name"] == f"First{number}"
        for number, user in enumerate(users)
    )


def test_should_raise_key_error_when_full_name_is_missing() -> None:
    users = [{"first_name": None, "last_name": "Holy"}]

    with pytest.raises(KeyError):
        restore_names(users)


def test_should_raise_index_error_when_full_name_is_empty() -> None:
    users = [{"last_name": "Holy", "full_name": ""}]

    with pytest.raises(IndexError):
        restore_names(users)


@pytest.mark.parametrize("users", [None, 123, [1], [None]])
def test_should_raise_type_error_when_users_has_incorrect_type(
    users: object,
) -> None:
    with pytest.raises(TypeError):
        restore_names(users)
