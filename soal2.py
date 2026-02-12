def is_armstrong(n: int) -> bool:
    """
    Checks whether a given integer is an Armstrong number.

    An Armstrong number is a number that is equal to the sum
    of its digits each raised to the power of the number of digits.

    Example:
        153 -> 1³ + 5³ + 3³ = 153

    Parameters
    ----------
    n : int
        A positive integer.

    Returns
    -------
    bool
        True if n is an Armstrong number, otherwise False.
    """
    digits = str(n)
    power = len(digits)
    total = sum(int(d) ** power for d in digits)

    return total == n


while True:
    user_input = input("Enter a positive integer: ").strip()

    if user_input.isdigit():
        num = int(user_input)
        break
    else:
        print("Please enter a valid positive integer.")

if is_armstrong(num):
    print("The number is an Armstrong number.")
else:
    print("The number is not an Armstrong number.")

