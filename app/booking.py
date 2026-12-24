
def validate_booking(
    start_hour,
    end_hour,
    existing_bookings=None
):
    """
    Validate a laboratory booking.

    Time is represented using 24-hour integers.
    Example: 9 means 9 AM, 14 means 2 PM.
    """

    opening_hour = 8
    closing_hour = 18
    minimum_duration = 1
    maximum_duration = 3

    # Rule 1: Check that the start time is within lab hours.
    if start_hour < opening_hour:
        return False, "Laboratory opens at 8 AM."

    # Rule 2: Check that the end time is within lab hours.
    if end_hour > closing_hour:
        return False, "Laboratory closes at 6 PM."

    # Rule 3: End time must be later than start time.
    if end_hour <= start_hour:
        return False, "End time must be after start time."

    # Calculate booking duration.
    duration = end_hour - start_hour

    # Rule 4: Check minimum duration.
    if duration < minimum_duration:
        return False, "Minimum booking duration is 1 hour."

    # Rule 5: Check maximum duration.
    if duration > maximum_duration:
        return False, "Maximum booking duration is 3 hours."

    # Rule 6: Check overlapping bookings.
    if existing_bookings is None:
        existing_bookings = []

    for existing_start, existing_end in existing_bookings:
        if start_hour < existing_end and end_hour > existing_start:
            return False, "This time slot is already booked."

    return True, "Booking is valid."
