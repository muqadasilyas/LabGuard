
from app.booking import validate_booking


def test_valid_booking():
    result = validate_booking(9, 11)
    assert result == (True, "Booking is valid.")


def test_booking_exceeds_maximum_duration():
    result = validate_booking(9, 13)
    assert result == (False, "Maximum booking duration is 3 hours.")


def test_booking_before_opening_time():
    result = validate_booking(7, 9)
    assert result == (False, "Laboratory opens at 8 AM.")


def test_overlapping_booking():
    result = validate_booking(9, 11, [(10, 12)])
    assert result == (False, "This time slot is already booked.")


def test_booking_starting_when_previous_booking_ends():
    result = validate_booking(12, 14, [(10, 12)])
    assert result == (True, "Booking is valid.")
