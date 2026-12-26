from app.restore_names import restore_names


def test_missing_first_name() -> None:
    users = [
        {"full_name": "John Smith"}
    ]

    restore_names(users)

    assert users[0]["first_name"] == "John"


def test_first_name_is_none() -> None:
    users = [
        {"full_name": "Anna Brown", "first_name": None}
    ]

    restore_names(users)

    assert users[0]["first_name"] == "Anna"


def test_first_name_already_exists() -> None:
    users = [
        {"full_name": "John Smith", "first_name": "Johnny"}
    ]

    restore_names(users)

    assert users[0]["first_name"] == "Johnny"


def test_multiple_users() -> None:
    users = [
        {"full_name": "John Smith"},
        {"full_name": "Anna Brown", "first_name": None},
        {"full_name": "Mike Green", "first_name": "Mike"}
    ]

    restore_names(users)

    assert users[0]["first_name"] == "John"
    assert users[1]["first_name"] == "Anna"
    assert users[2]["first_name"] == "Mike"


def test_empty_list() -> None:
    users = []

    result = restore_names(users)

    assert result is None
    assert users == []
