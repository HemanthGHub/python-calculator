import math


def sine(degrees):
    return round(math.sin(math.radians(degrees)), 10)


def cosine(degrees):
    return round(math.cos(math.radians(degrees)), 10)


def tangent(degrees):
    if degrees % 180 == 90:
        raise ValueError("Tangent is undefined for this angle")
    return round(math.tan(math.radians(degrees)), 10)


def log10(a):
    if a <= 0:
        raise ValueError("Logarithm needs a positive number")
    return math.log10(a)


def natural_log(a):
    if a <= 0:
        raise ValueError("Logarithm needs a positive number")
    return math.log(a)


def factorial(a):
    if a < 0 or not a.is_integer() or a > 170:
        raise ValueError("Factorial needs a whole number from 0 to 170")
    return math.factorial(int(a))
