
def validate_safety(
    student_name,
    training_completed,
    training_valid,
    requires_special_training=False,
    special_training_completed=False
):
    """Check whether a student meets laboratory safety requirements."""

    # Rule 1: Student name is required.
    if not student_name or not student_name.strip():
        return False, "Student name is required."

    # Rule 2: General safety training must be completed.
    if not training_completed:
        return False, "Complete the general safety training first."

    # Rule 3: Training must not be expired.
    if not training_valid:
        return False, "Safety training has expired."

    # Rule 4: Some equipment requires additional training.
    if requires_special_training and not special_training_completed:
        return False, "Special equipment training is required."

    return True, "Safety requirements satisfied."
