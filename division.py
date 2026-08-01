def divide_two_digit_numbers(dividend, divisor):
    """Return the quotient of two numbers from 10 to 99."""
    if not 10 <= dividend <= 99 or not 10 <= divisor <= 99:
        raise ValueError("Both numbers must be two-digit numbers (10-99).")
    return dividend / divisor


if __name__ == "__main__":
    dividend = int(input("Enter the first two-digit number: "))
    divisor = int(input("Enter the second two-digit number: "))
    print("Quotient:", divide_two_digit_numbers(dividend, divisor))
