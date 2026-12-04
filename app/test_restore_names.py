import pytest
from app.restore_names import restore_names


@pytest.mark.parametrize(
    "user, expected",
    [
        ({"full_name": "Jack Holy", "first_name": None}, "Jack"),
        ({"full_name": "Ernest Holy", "first_name": "Ernest"}, "Ernest"),
        ({"full_name": "David Moo"}, "David"),
    ]
)
def test_restore_names(user: dict, expected: str) -> None:
    result = restore_names([user])

    assert user["first_name"] == expected
    assert result is None
