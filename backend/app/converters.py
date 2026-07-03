"""Unit conversion functions for length, weight, and temperature."""

# TODO: Define LENGTH_UNITS dictionary with unit symbols and their base values (meters)
# LENGTH_UNITS = { ... }

# TODO: Define WEIGHT_UNITS dictionary with unit symbols and their base values (grams)
# WEIGHT_UNITS = { ... }

# TODO: Define TEMPERATURE_UNITS set with valid temperature units
# TEMPERATURE_UNITS = { ... }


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
    pass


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
    pass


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
    pass


def is_valid_length_unit(unit: str) -> bool:
    """Check if unit is a valid length unit."""
    # TODO: Implement validation
    pass


def is_valid_weight_unit(unit: str) -> bool:
    """Check if unit is a valid weight unit."""
    # TODO: Implement validation
    pass


def is_valid_temperature_unit(unit: str) -> bool:
    """Check if unit is a valid temperature unit."""
    # TODO: Implement validation
    pass
