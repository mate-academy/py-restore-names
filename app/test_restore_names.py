from app.restore_names import restore_names


def test_restores_first_name_when_it_is_none() -> None:
    users = [
        {
            "first_name": None,
            "last_name": "Holy",
            "full_name": "Jack Holy",
        },
    ]

    restore_names(users)

    assert users == [
        {
            "first_name": "Jack",
            "last_name": "Holy",
            "full_name": "Jack Holy",
        },
    ]


def test_restores_first_name_when_key_is_missing() -> None:
    users = [
        {
            "last_name": "Adams",
            "full_name": "Mike Adams",
        },
    ]

    restore_names(users)

    assert users == [
        {
            "first_name": "Mike",
            "last_name": "Adams",
            "full_name": "Mike Adams",
        },
    ]


def test_does_not_change_existing_first_name() -> None:
    users = [
        {
            "first_name": "Mike",
            "last_name": "Adams",
            "full_name": "Michael Adams",
        },
    ]

    restore_names(users)

    assert users[0]["first_name"] == "Mike"


def test_restores_every_user_in_the_list() -> None:
    users = [
        {"first_name": None, "last_name": "Holy", "full_name": "Jack Holy"},
        {"last_name": "Adams", "full_name": "Mike Adams"},
    ]

    restore_names(users)

    assert [user["first_name"] for user in users] == ["Jack", "Mike"]


def test_returns_none() -> None:
    assert restore_names([]) is None
