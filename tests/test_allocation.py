
from app.allocation import validate_allocation


def test_valid_lab_allocation():
    result = validate_allocation(
        "Computer Lab", 20, 30,
        {"Computer": 10}, {"Computer": 15}
    )
    assert result == (True, "Laboratory allocation approved.")


def test_students_exceed_lab_capacity():
    result = validate_allocation("Computer Lab", 35, 30)
    assert result == (
        False,
        "Requested students exceed laboratory capacity."
    )


def test_zero_students():
    result = validate_allocation("Computer Lab", 0, 30)
    assert result == (False, "At least one student is required.")


def test_insufficient_equipment():
    result = validate_allocation(
        "Computer Lab", 20, 30,
        {"Computer": 10}, {"Computer": 5}
    )
    assert result == (False, "Not enough Computer available.")


def test_empty_lab_name():
    result = validate_allocation("", 20, 30)
    assert result == (False, "Laboratory name is required.")


def test_unavailable_projector():
    result = validate_allocation(
        "Computer Lab", 20, 30,
        {"Projector": 1}, {}
    )
    assert result == (False, "Not enough Projector available.")


def test_exact_lab_capacity():
    result = validate_allocation("Computer Lab", 30, 30)
    assert result == (True, "Laboratory allocation approved.")


def test_exact_available_equipment():
    result = validate_allocation(
        "Computer Lab", 20, 30,
        {"Computer": 10}, {"Computer": 10}
    )
    assert result == (True, "Laboratory allocation approved.")
