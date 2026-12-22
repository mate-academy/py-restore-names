from app.restore_names import restore_names


def test_restore_name_if_name_not_exist() -> None:
    users = [
        {
            "last_name": "Adams",
            "full_name": "Mike Adams"
        }]
    restore_names(users)
    assert users[0]["first_name"] == "Mike"


def test_restore_name_if_name_is_none() -> None:
    users = [
        {
            "first_name": None,
            "last_name": "Holy",
            "full_name": "Jack Holy"
        }]
    restore_names(users)
    assert users[0]["first_name"] == "Jack"


def test_return_none() -> None:
    users = [
        {
            "last_name": "Adams",
            "full_name": "Mike Adams"
        }]
    assert restore_names(users) is None
