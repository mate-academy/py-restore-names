import pytest

from app.restore_names import restore_names
from typing import List


@pytest.mark.parametrize(
    "users",
    [
        [
            {
                "first_name": None,
                "last_name": "Holy",
                "full_name": "Jack Holy",
            }
        ]
    ]
)
def test_first_name_completed_when_none(users: List[dict]) -> None:
    restore_names(users)
    assert (
        users == [
            {
                "first_name": "Jack",
                "last_name": "Holy",
                "full_name": "Jack Holy",
            }
        ]
    )


@pytest.mark.parametrize(
    "users",
    [
        [
            {
                "last_name": "Holy",
                "full_name": "Jack Holy",
            }
        ]
    ]
)
def test_first_name_completed_when_missing(users: List[dict]) -> None:
    restore_names(users)
    assert (
        users == [
            {
                "first_name": "Jack",
                "last_name": "Holy",
                "full_name": "Jack Holy",
            }
        ]
    )


@pytest.mark.parametrize(
    "users",
    [
        [
            {
                "first_name": "Jack",
                "last_name": "Holy",
                "full_name": "Jack Holy",
            }
        ]
    ]
)
def test_no_restore(users: List[dict]) -> None:
    restore_names(users)
    assert (
        users == [
            {
                "first_name": "Jack",
                "last_name": "Holy",
                "full_name": "Jack Holy",
            }
        ]
    )
