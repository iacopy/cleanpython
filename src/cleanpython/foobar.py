"""
Basic module with a simple function.
"""


def sum_two_numbers(num_1: float, num_2: float) -> float:
    """
    Simple function that returns the sum of two numbers.
    """
    return num_1 + num_2


if __name__ == "__main__":
    print(sum_two_numbers(7, 3))
