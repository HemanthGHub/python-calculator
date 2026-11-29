import math


def power(a, b):
    try:
        return math.pow(a, b)
    except (ValueError, OverflowError):
        raise ValueError("Cannot calculate this power")


def square_root(a):
    if a < 0:
        raise ValueError("Cannot find the square root of a negative number")
    return math.sqrt(a)


def percentage(a, b):
    return a * b / 100


def modulus(a, b):
    if b == 0:
        raise ValueError("Cannot find modulus by zero")
    return a % b
