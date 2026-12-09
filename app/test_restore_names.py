from app.restore_names import restore_names


def test_restore_name_when_first_name_is_none() -> None:
    users = [{"first_name": None, "full_name": "Jack Holy"}]
    result = restore_names(users)
    assert users[0]["first_name"] == "Jack"
    assert result is None


def test_restore_name_when_first_name_is_missing() -> None:
    users = [{"full_name": "Jack Holy"}]
    result = restore_names(users)
    assert users[0]["first_name"] == "Jack"
    assert result is None


def test_restore_name_with_first_name() -> None:
    users = [{"first_name": "Jack", "full_name": "John Holy"}]
    result = restore_names(users)
    assert users[0]["first_name"] == "Jack"
    assert result is None


def test_restore_name_with_list_of_names() -> None:
    users = [
        {"first_name": None, "full_name": "Jack Holy"},
        {"full_name": "Mike Adams"},
        {"first_name": "Anna", "full_name": "Anna Smith"},
    ]
    restore_names(users)
    assert users == [
        {"first_name": "Jack", "full_name": "Jack Holy"},
        {"first_name": "Mike", "full_name": "Mike Adams"},
        {"first_name": "Anna", "full_name": "Anna Smith"},
    ]
