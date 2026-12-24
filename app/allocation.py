
def validate_allocation(
    lab_name,
    requested_students,
    lab_capacity,
    requested_resources=None,
    available_resources=None
):
    """Validate laboratory space and equipment allocation."""

    # Rule 1: Lab name must not be empty.
    if not lab_name or not lab_name.strip():
        return False, "Laboratory name is required."

    # Rule 2: Student count must be positive.
    if requested_students <= 0:
        return False, "At least one student is required."

    # Rule 3: Lab capacity must be positive.
    if lab_capacity <= 0:
        return False, "Laboratory capacity must be positive."

    # Rule 4: Requested students cannot exceed lab capacity.
    if requested_students > lab_capacity:
        return False, "Requested students exceed laboratory capacity."

    # Use empty dictionaries if no resources are provided.
    if requested_resources is None:
        requested_resources = {}

    if available_resources is None:
        available_resources = {}

    # Rule 5: Check every requested resource.
    for resource_name, quantity in requested_resources.items():

        if not resource_name or not resource_name.strip():
            return False, "Resource name is required."

        if quantity <= 0:
            return False, "Resource quantity must be positive."

        available = available_resources.get(resource_name, 0)

        if available < 0:
            return False, "Available resource quantity cannot be negative."

        if quantity > available:
            return False, f"Not enough {resource_name} available."

    return True, "Laboratory allocation approved."
