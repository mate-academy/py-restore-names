from copy import deepcopy
from typing import List

import pytest

from app import restore_names


@pytest.mark.parametrize(
    "users,expected",
    [
        pytest.param(
            [
                {
                    "first_name": None,
                    "last_name": "Holy",
                    "full_name": "Jack Holy",
                },
            ],
            [
                {
                    "first_name": "Jack",
                    "last_name": "Holy",
                    "full_name": "Jack Holy",
                },
            ],
            id="first_name is None",
        ),
        pytest.param(
            [{"last_name": "Adams", "full_name": "Mike Adams"}],
            [
                {
                    "first_name": "Mike",
                    "last_name": "Adams",
                    "full_name": "Mike Adams",
                },
            ],
            id="first_name is missing",
        ),
        pytest.param(
            [
                {
                    "first_name": "John",
                    "last_name": "Doe",
                    "full_name": "Johnny Doe",
                },
            ],
            [
                {
                    "first_name": "John",
                    "last_name": "Doe",
                    "full_name": "Johnny Doe",
                },
            ],
            id="existing first_name is kept",
        ),
        pytest.param(
            [
                {
                    "first_name": None,
                    "last_name": "Holy",
                    "full_name": "Jack Holy",
                },
                {"last_name": "Adams", "full_name": "Mike Adams"},
            ],
            [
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
            ],
            id="mixed users",
        ),
    ],
)
def test_restore_names(users: List[dict], expected: List[dict]) -> None:
    users = deepcopy(users)
    assert restore_names.restore_names(users) is None
    assert users == expected
