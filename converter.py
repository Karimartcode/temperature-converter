def celsius_to_fahrenheit(c):
    return c * 9/5 + 32


def fahrenheit_to_celsius(f):
    return (f - 32) * 5/9


def celsius_to_kelvin(c):
    return c + 273.15


def kelvin_to_celsius(k):
    return k - 273.15


def fahrenheit_to_kelvin(f):
    return celsius_to_kelvin(fahrenheit_to_celsius(f))


def kelvin_to_fahrenheit(k):
    return celsius_to_fahrenheit(kelvin_to_celsius(k))


CONVERSIONS = {
    ("C", "F"): celsius_to_fahrenheit,
    ("F", "C"): fahrenheit_to_celsius,
    ("C", "K"): celsius_to_kelvin,
    ("K", "C"): kelvin_to_celsius,
    ("F", "K"): fahrenheit_to_kelvin,
    ("K", "F"): kelvin_to_fahrenheit,
}
