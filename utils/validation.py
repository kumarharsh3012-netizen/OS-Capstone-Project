
def validate_input(blocks, processes):
    if not blocks or not processes:
        return False, "Memory blocks and processes cannot be empty."

    if any(not isinstance(x, int) or x <= 0 for x in blocks):
        return False, "All memory block sizes must be positive integers."

    if any(not isinstance(x, int) or x <= 0 for x in processes):
        return False, "All process sizes must be positive integers."

    return True, "Input is valid."
