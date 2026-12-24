
from app.safety import validate_safety


def test_all_safety_requirements_satisfied():
    result = validate_safety("Ali", True, True)
    assert result == (True, "Safety requirements satisfied.")


def test_general_training_incomplete():
    result = validate_safety("Ali", False, True)
    assert result == (False, "Complete the general safety training first.")


def test_training_expired():
    result = validate_safety("Ali", True, False)
    assert result == (False, "Safety training has expired.")


def test_special_equipment_training_required():
    result = validate_safety("Ali", True, True, True, False)
    assert result == (False, "Special equipment training is required.")


def test_special_equipment_training_completed():
    result = validate_safety("Ali", True, True, True, True)
    assert result == (True, "Safety requirements satisfied.")


def test_empty_student_name():
    result = validate_safety("", True, True)
    assert result == (False, "Student name is required.")
