def subtract_two_digit_numbers(first_number, second_number):
    """Return the difference between two numbers from 10 to 99."""
    if not 10 <= first_number <= 99 or not 10 <= second_number <= 99:
        raise ValueError("Both numbers must be two-digit numbers (10-99).")
    return first_number - second_number


if __name__ == "__main__":
    first_number = int(input("Enter the first two-digit number: "))
    second_number = int(input("Enter the second two-digit number: "))
    print("Difference:", subtract_two_digit_numbers(first_number, second_number))
