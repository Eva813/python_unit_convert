"""Unit conversion functions for length, weight, and temperature."""

# TODO: Define LENGTH_UNITS dictionary with unit symbols and their base values (meters)
# LENGTH_UNITS = { ... }
LENGTH_UNITS = {
    "mm": 0.001,       # millimeter
    "cm": 0.01,        # centimeter
    "dm": 0.1,         # decimeter
    "m": 1.0,          # meter (base unit)
    "km": 1000.0,      # kilometer
    "in": 0.0254,      # inch
    "ft": 0.3048,      # foot
    "yd": 0.9144,      # yard
    "mi": 1609.344,    # mile
    "nmi": 1852.0      # nautical mile

}

# TODO: Define WEIGHT_UNITS dictionary with unit symbols and their base values (grams)
# WEIGHT_UNITS = { ... }
WEIGHT_UNITS = {
    "mg": 0.001,        # milligram
    "g": 1.0,           # gram (base unit)
    "kg": 1000.0,       # kilogram
    "t": 1_000_000.0,   # metric ton (tonne)

    "oz": 28.349523125, # ounce
    "lb": 453.59237,    # pound
    "st": 6350.29318,   # stone
    "ton": 907184.74    # US short ton
}

# TODO: Define TEMPERATURE_UNITS set with valid temperature units
# TEMPERATURE_UNITS = { ... }
TEMPERATURE_UNITS = {
    "C",  # Celsius
    "F",  # Fahrenheit
    "K"   # Kelvin
}


def convert_length(value: float, from_unit: str, to_unit: str) -> float:
    """
    Convert between length units.
    
    Args:
        value: The value to convert
        from_unit: Source unit symbol (mm, cm, m, km, in, ft, yd, mi)
        to_unit: Target unit symbol
        
    Returns:
        Converted value rounded to 2 decimal places
        
    Raises:
        ValueError: If units are invalid
    """
    # TODO: Implement length conversion logic
    if from_unit not in LENGTH_UNITS or to_unit not in LENGTH_UNITS:
        raise ValueError(f"Invalid length unit: {from_unit} or {to_unit}")
    base_value = value * LENGTH_UNITS[from_unit]  # Convert to meters
    converted_value = base_value / LENGTH_UNITS[to_unit]  # Convert to target unit
    return round(converted_value, 2)

def convert_weight(value: float, from_unit: str, to_unit: str) -> float:
    """
    Convert between weight units.
    
    Args:
        value: The value to convert
        from_unit: Source unit symbol (mg, g, kg, oz, lb)
        to_unit: Target unit symbol
        
    Returns:
        Converted value rounded to 2 decimal places
        
    Raises:
        ValueError: If units are invalid
    """
    # TODO: Implement weight conversion logic
    if from_unit not in WEIGHT_UNITS or to_unit not in WEIGHT_UNITS:
        raise ValueError(f"Invalid length unit: {from_unit} or {to_unit}")
    base_value = value * WEIGHT_UNITS[from_unit]
    converted_value = base_value / WEIGHT_UNITS[to_unit]
    return round(converted_value, 2)


def convert_temperature(value: float, from_unit: str, to_unit: str) -> float:
    """
    Convert between temperature units.
    
    Args:
        value: The value to convert
        from_unit: Source unit symbol (C, F, K)
        to_unit: Target unit symbol
        
    Returns:
        Converted value rounded to 2 decimal places
        
    Raises:
        ValueError: If units are invalid or Kelvin is negative
    """
    # TODO: Implement temperature conversion logic
    if from_unit not in TEMPERATURE_UNITS or to_unit not in TEMPERATURE_UNITS:
        raise ValueError(f"Invalid temperature unit: {from_unit} or {to_unit}")
    # k 不可為 0 
    if from_unit == "K" and value < 0:
        raise ValueError("Temperature in Kelvin cannot be negative.")
    if to_unit == "K" and value < 0:
        raise ValueError("Temperature in Kelvin cannot be negative.")

    # Step 1: 轉成 Celsius (base temp)
    if from_unit == "C":
        base_temp = value

    elif from_unit == "F":
        base_temp = (value - 32) * 5 / 9

    elif from_unit == "K":
        base_temp = value - 273.15

    # Step 2: Celsius 轉成目標單位
    if to_unit == "C":
        result = base_temp

    elif to_unit == "F":
        result = base_temp * 9 / 5 + 32

    elif to_unit == "K":
        result = base_temp + 273.15
    return round(result, 2)


def is_valid_length_unit(unit: str) -> bool:
    """Check if unit is a valid length unit."""
    # TODO: Implement validation
    return unit in LENGTH_UNITS
    pass


def is_valid_weight_unit(unit: str) -> bool:
    """Check if unit is a valid weight unit."""
    # TODO: Implement validation
    return unit in WEIGHT_UNITS
    pass


def is_valid_temperature_unit(unit: str) -> bool:
    """Check if unit is a valid temperature unit."""
    # TODO: Implement validation
    return unit in TEMPERATURE_UNITS
    pass
