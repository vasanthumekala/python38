def find_max(numbers):
    """Finds the maximum element in a list."""
    if not numbers:
        return None
    max_element = numbers[0]
    for number in numbers:
        if number > max_element:
            max_element = number
    return max_element

# Example Usage:
my_list = [10, 20, 4, 45, 99]
print(f"The largest element in the list is {find_max(my_list)}")
