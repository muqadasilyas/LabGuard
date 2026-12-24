
from app.resources import validate_resource


def test_valid_resource_request():
    result = validate_resource("Computer", 5, 10)
    assert result == (True, "Resource request approved.")


def test_insufficient_resources():
    result = validate_resource("Computer", 12, 10)
    assert result == (False, "Not enough resources available.")


def test_zero_requested_quantity():
    result = validate_resource("Computer", 0, 10)
    assert result == (False, "Requested quantity must be positive.")


def test_resource_under_maintenance():
    result = validate_resource("Computer", 3, 10, True)
    assert result == (False, "Resource is under maintenance.")


def test_empty_resource_name():
    result = validate_resource("", 2, 10)
    assert result == (False, "Resource name is required.")


def test_exact_available_quantity():
    result = validate_resource("Computer", 10, 10)
    assert result == (True, "Resource request approved.")
