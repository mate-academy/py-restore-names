from app import restore_names


def test_should_restore_first_name_when_it_is_none() -> None:
    users = [
        {
            "first_name": None,
            "last_name": "Holy",
            "full_name": "Jack Holy"
        }
    ]
    restore_names.restore_names(users)
    assert users == [
        {
            "first_name": "Jack",
            "last_name": "Holy",
            "full_name": "Jack Holy"
        }
    ]


def test_should_add_first_name_when_key_is_missing() -> None:
    users = [
        {
            "last_name": "Adams",
            "full_name": "Mike Adams",
        }
    ]
    restore_names.restore_names(users)
    assert users == [
        {
            "first_name": "Mike",
            "last_name": "Adams",
            "full_name": "Mike Adams"
        }
    ]


def test_should_not_change_first_name_when_it_already_exists() -> None:
    users = [
        {
            "first_name": "Johny",
            "last_name": "Holy",
            "full_name": "Jack Holy"
        }
    ]
    restore_names.restore_names(users)
    assert users == [
        {
            "first_name": "Johny",
            "last_name": "Holy",
            "full_name": "Jack Holy"
        }
    ]


def test_should_restore_names_for_all_users_in_list() -> None:
    users = [
        {
            "first_name": None,
            "last_name": "Holy",
            "full_name": "Jack Holy"
        },
        {
            "first_name": "Johny",
            "last_name": "Holy",
            "full_name": "Jack Holy"
        },
        {
            "last_name": "Adams",
            "full_name": "Mike Adams",
        }
    ]
    restore_names.restore_names(users)
    assert users == [
        {
            "first_name": "Jack",
            "last_name": "Holy",
            "full_name": "Jack Holy"
        },
        {
            "first_name": "Johny",
            "last_name": "Holy",
            "full_name": "Jack Holy"
        },
        {
            "first_name": "Mike",
            "last_name": "Adams",
            "full_name": "Mike Adams"
        }
    ]


def test_should_return_none_after_restoring_names() -> None:
    users = [
        {
            "last_name": "Adams",
            "full_name": "Mike Adams"
        }
    ]
    assert restore_names.restore_names(users) is None


def test_should_do_nothing_when_users_list_is_empty() -> None:
    users = []
    restore_names.restore_names(users)
    assert users == []


def test_should_use_first_word_of_full_name_when_it_has_many_words() -> None:
    users = [
        {
            "last_name": "Smith",
            "full_name": "Marry Ann Smith"
        }
    ]
    restore_names.restore_names(users)
    assert users == [
        {
            "first_name": "Marry",
            "last_name": "Smith",
            "full_name": "Marry Ann Smith"
        }
    ]
