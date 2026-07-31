def add_two_digit_numbers(first_number, second_number):
    """Return the sum of two numbers between 10 and 99."""
    if not 10 <= first_number <= 99 or not 10 <= second_number <= 99:
        raise ValueError("Both numbers must be two-digit numbers (10-99).")
    return first_number + second_number


if __name__ == "__main__":
    first_number = int(input("Enter the first two-digit number: "))
    second_number = int(input("Enter the second two-digit number: "))
    print("Sum:", add_two_digit_numbers(first_number, second_number))
