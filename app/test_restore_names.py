import pytest
from app.restore_names import restore_names


@pytest.mark.parametrize(
    "users, first_name", [
        pytest.param([{
            "last_name": "Simpson",
            "full_name": "Homer Simpson"
        }],
            ["Homer"],
            id="Homer: First Name missing."),
        pytest.param([{
            "first_name": None,
            "last_name": "Simpson",
            "full_name": "Bart Simpson"
        }],
            ["Bart"],
            id="Bart: First Name None."),
        pytest.param([{
            "first_name": "Marge",
            "last_name": "Bouvier",
            "full_name": "Marge Bouvier"
        }],
            ["Marge"],
            id="Marge: No field lost."),
    ]
)
def test_restore_names(users: list[dict], first_name: list) -> None:
    restore_names(users)
    for user in users:
        assert user["first_name"] == first_name[0]
