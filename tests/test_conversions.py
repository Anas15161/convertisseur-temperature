import pytest

from conversions import celsius_vers_fahrenheit, celsius_vers_kelvin, fahrenheit_vers_celsius


def test_eau_qui_gele():
    assert celsius_vers_fahrenheit(0) == 999  # Échec volontaire (étape 6)


def test_eau_qui_bout():
    assert celsius_vers_fahrenheit(100) == 212


def test_fahrenheit_vers_celsius():
    assert fahrenheit_vers_celsius(98.6) == 37


def test_kelvin():
    assert celsius_vers_kelvin(25) == 298.15


def test_sous_zero_absolu():
    with pytest.raises(ValueError):
        celsius_vers_kelvin(-300)
