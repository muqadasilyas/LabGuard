
def validate_resource(
    resource_name,
    requested_quantity,
    available_quantity,
    under_maintenance=False
):
    """Validate a request for laboratory equipment."""

    if not resource_name or not resource_name.strip():
        return False, "Resource name is required."

    if requested_quantity <= 0:
        return False, "Requested quantity must be positive."

    if available_quantity < 0:
        return False, "Available quantity cannot be negative."

    if under_maintenance:
        return False, "Resource is under maintenance."

    if requested_quantity > available_quantity:
        return False, "Not enough resources available."

    return True, "Resource request approved."
