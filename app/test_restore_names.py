import pytest
from typing import List
from app.restore_names import restore_names


@pytest.mark.parametrize(
    "users, result_name",
    [
        (
            [{"first_name": None,
              "last_name": "Holy",
              "full_name": "Jack Holy"}],
            "Jack",
        ),
        (
            [{"last_name": "Adams", "full_name": "Mike Adams"}],
            "Mike"
        )
    ]
)
def test_full_name(users: List[dict], result_name: str) -> None:
    restore_names(users)
    assert users[0]["first_name"] == result_name
