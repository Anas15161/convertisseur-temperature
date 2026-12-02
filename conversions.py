"""Conversions de températures."""

ZERO_ABSOLU_C = -273.15


def verifier_celsius(c):
    if c < ZERO_ABSOLU_C:
        raise ValueError(f"{round(c, 2)} °C est sous le zéro absolu")


def celsius_vers_fahrenheit(c):
    verifier_celsius(c)
    return round(c * 9 / 5 + 32, 2)


def fahrenheit_vers_celsius(f):
    c = (f - 32) * 5 / 9
    verifier_celsius(c)
    return round(c, 2)


def celsius_vers_kelvin(c):
    verifier_celsius(c)
    return round(c - ZERO_ABSOLU_C, 2)
