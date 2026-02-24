def convertToFahrenheit(degreesCelsius):
    """ Convert degrees Celsius to degrees Fahrenheit."
    Args:
        degreesCelsius (float): represents the temperature in degrees Celsius.
    Returns:        float: the temperature in degrees Fahrenheit.
    """

    return degreesCelsius * (9/5) + 32


def convertToCelsius(degreesFahrenheit):
    """ Convert degrees Fahrenheit to degrees Celsius."
    Args:
        degreesFahrenheit (float): represents the temperature in degrees Fahrenheit.
    Returns:        float: the temperature in degrees Celsius.
    """

    return (degreesFahrenheit - 32) * (5/9)


assert  convertToCelsius(0) == -17.77777777777778
assert convertToCelsius(180) == 82.22222222222223
assert convertToFahrenheit(0) == 32
assert convertToFahrenheit(100) == 212
assert convertToCelsius(convertToFahrenheit(15)) == 15