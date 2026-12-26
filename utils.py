def calculate_average(numbers):
    """Return the mean of numbers, or 0 if there are none."""
    numbers = list(numbers or [])
    if not numbers:
        return 0
    total = 0
    for num in numbers:
        total += num
    return total / len(numbers)


def get_user_name(user):
    """Return the user's name in uppercase, or "" if it is missing."""
    name = (user or {}).get("name")
    if name is None:
        return ""
    return str(name).upper()
