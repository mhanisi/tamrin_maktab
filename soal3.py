
import time
from functools import wraps


def process_time(func):
    """
    Decorator that measures execution time and counts function calls.

    Adds the following attributes to the wrapped function:
        call_count (int): Number of times the function was invoked.
        total_time (float): Total accumulated execution time.
        reset(): Resets call_count and total_time.
    """
    @wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.call_count += 1
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()
        wrapper.total_time += (end - start)
        return result

    wrapper.call_count = 0
    wrapper.total_time = 0.0

    def reset():
        """Reset call counter and execution time."""
        wrapper.call_count = 0
        wrapper.total_time = 0.0

    wrapper.reset = reset
    return wrapper


def cache(func):
    """
    Memoization decorator.

    Stores computed results in a dictionary using function
    arguments as keys (if hashable).

    Adds:
        clear_cache(): Clears all stored cached values.
    """
    storage = {}

    @wraps(func)
    def wrapper(*args):
        try:
            key = tuple(args)
            hash(key)
        except TypeError:
            return func(*args)

        if key in storage:
            return storage[key]

        result = func(*args)
        storage[key] = result
        return result

    wrapper.clear_cache = lambda: storage.clear()
    return wrapper


@process_time
@cache
def lucas(n: int) -> int:
    """
    Compute the nth Lucas number recursively.

    Args:
        n (int): Non-negative integer.

    Returns:
        int: The nth Lucas number.

    Raises:
        ValueError: If n is negative.
    """
    if n < 0:
        raise ValueError("n must be non-negative.")
    if n == 0:
        return 2
    if n == 1:
        return 1
    return lucas(n - 1) + lucas(n - 2)


@process_time
@cache
def combination(n: int, r: int) -> int:
    """
    Compute the binomial coefficient C(n, r) recursively.

    Args:
        n (int): Non-negative integer.
        r (int): Integer satisfying 0 <= r <= n.

    Returns:
        int: The binomial coefficient.

    Raises:
        ValueError: If inputs are invalid.
    """
    if n < 0 or r < 0 or r > n:
        raise ValueError("Must satisfy 0 <= r <= n.")
    if r == 0 or r == n:
        return 1
    return combination(n - 1, r - 1) + combination(n - 1, r)


def get_int(prompt: str) -> int:
    """
    Prompt the user until a valid integer is entered.

    Args:
        prompt (str): Message displayed to the user.

    Returns:
        int: A valid integer input.
    """
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input! Please enter an integer.")


def get_n_r() -> tuple[int, int]:
    """
    Prompt user for valid n and r values.

    Ensures:
        - n >= 0
        - r >= 0
        - r <= n

    Returns:
        tuple[int, int]: Valid (n, r) pair.
    """
    while True:
        n = get_int("Enter n: ")
        r = get_int("Enter r: ")

        if n < 0 or r < 0:
            print("n and r must be non-negative.")
        elif r > n:
            print("r must not be greater than n.")
        else:
            return n, r


if __name__ == "__main__":

    while True:
        print("\n===== MENU =====")
        print("1. Lucas")
        print("2. Combination (Binomial Coefficient)")
        print("0. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            n = get_int("Enter n for Lucas: ")

            lucas.reset()
            lucas.clear_cache()

            try:
                result = lucas(n)
                print(f"Lucas({n}) = {result}")
                print("Number of calls:", lucas.call_count)
                print("Execution time:", lucas.total_time)
            except ValueError as e:
                print("Error:", e)

        elif choice == "2":
            n, r = get_n_r()

            combination.reset()
            combination.clear_cache()

            try:
                result = combination(n, r)
                print(f"C({n},{r}) = {result}")
                print("Number of calls:", combination.call_count)
                print("Execution time:", combination.total_time)
            except ValueError as e:
                print("Error:", e)

        elif choice == "0":
            print("Exiting program...")
            break

        else:
            print("Invalid choice! Please select 1, 2, or 0.")
