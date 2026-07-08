"""FastAPI routes - Unit Converter API endpoints."""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

# TODO: Import converter functions from app.converters
# from app.converters import convert_length, convert_weight, convert_temperature
from app.converters import (
    convert_length, convert_weight, convert_temperature,
    is_valid_length_unit, is_valid_weight_unit, is_valid_temperature_unit,
    LENGTH_UNITS, WEIGHT_UNITS, TEMPERATURE_UNITS
)

router = APIRouter()


# ==================== Request/Response Models ====================

class LengthConvertRequest(BaseModel):
    """Request model for length conversion."""
    value: float = Field(..., gt=0, description="Value to convert")
    from_unit: str = Field(..., description="Source unit (mm, cm, m, km, in, ft, yd, mi)")
    to_unit: str = Field(..., description="Target unit")


class WeightConvertRequest(BaseModel):
    """Request model for weight conversion."""
    value: float = Field(..., gt=0, description="Value to convert")
    from_unit: str = Field(..., description="Source unit (mg, g, kg, oz, lb)")
    to_unit: str = Field(..., description="Target unit")


class TemperatureConvertRequest(BaseModel):
    """Request model for temperature conversion."""
    value: float = Field(..., description="Temperature value to convert")
    from_unit: str = Field(..., description="Source unit (C, F, K)")
    to_unit: str = Field(..., description="Target unit (C, F, K)")


class ConvertResponse(BaseModel):
    """Standard response model for conversion results."""
    value: float
    from_unit: str
    to_unit: str
    result: float


# ==================== Length Conversion ====================

@router.get("/length")
async def api_get_length_units():
    """Get list of available length units."""
    # TODO: Return list of available length units and their symbols
    # Return format: {"units": ["mm", "cm", "m", "km", "in", "ft", "yd", "mi"]}
    return {"units": list(LENGTH_UNITS.keys())}
    pass


@router.post("/length", response_model=ConvertResponse)
async def api_convert_length(request: LengthConvertRequest):
    """Convert length between units.
    
    Example:
    POST /api/length
    {
        "value": 100,
        "from_unit": "m",
        "to_unit": "km"
    }
    """
    # TODO: Validate from_unit using is_valid_length_unit()
    # TODO: Validate to_unit using is_valid_length_unit()
    # TODO: Call convert_length(value, from_unit, to_unit)
    # TODO: Handle ValueError and return 400 Bad Request
    # TODO: Return ConvertResponse with result\
    if not is_valid_length_unit(request.from_unit):
        raise HTTPException(status_code=400, detail=f"Invalid from_unit: {request.from_unit}")
    if not is_valid_length_unit(request.to_unit):
        raise HTTPException(status_code=400, detail=f"Invalid to_unit: {request.to_unit}")
    try:
        result = convert_length(request.value, request.from_unit, request.to_unit)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    return ConvertResponse(
        value=request.value,
        from_unit=request.from_unit,
        to_unit=request.to_unit,
        result=result
    )


# ==================== Weight Conversion ====================

@router.get("/weight")
async def api_get_weight_units():
    """Get list of available weight units."""
    # TODO: Return list of available weight units and their symbols
    # Return format: {"units": ["mg", "g", "kg", "oz", "lb"]}
    return {"units": list(WEIGHT_UNITS.keys())}


@router.post("/weight", response_model=ConvertResponse)
async def api_convert_weight(request: WeightConvertRequest):
    """Convert weight between units.
    
    Example:
    POST /api/weight
    {
        "value": 1,
        "from_unit": "kg",
        "to_unit": "lb"
    }
    """
    # TODO: Validate from_unit using is_valid_weight_unit()
    # TODO: Validate to_unit using is_valid_weight_unit()
    # TODO: Call convert_weight(value, from_unit, to_unit)
    # TODO: Handle ValueError and return 400 Bad Request
    # TODO: Return ConvertResponse with result
    if not is_valid_weight_unit(request.from_unit):
        raise HTTPException(status_code=400, detail=f"Invalid from_unit: {request.from_unit}")
    if not is_valid_weight_unit(request.to_unit):
        raise HTTPException(status_code=400, detail=f"Invalid to_unit: {request.to_unit}")
    try:
        result = convert_weight(request.value, request.from_unit, request.to_unit)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    return ConvertResponse(
        value=request.value,
        from_unit=request.from_unit,
        to_unit=request.to_unit,
        result=result
    )
    pass


# ==================== Temperature Conversion ====================

@router.get("/temperature")
async def api_get_temperature_units():
    """Get list of available temperature units."""
    # TODO: Return list of available temperature units
    # Return format: {"units": ["C", "F", "K"]}
    return {"units": list(TEMPERATURE_UNITS)}


@router.post("/temperature", response_model=ConvertResponse)
async def api_convert_temperature(request: TemperatureConvertRequest):
    """Convert temperature between units.
    
    Example:
    POST /api/temperature
    {
        "value": 0,
        "from_unit": "C",
        "to_unit": "F"
    }
    """
    # TODO: Validate from_unit using is_valid_temperature_unit()
    # TODO: Validate to_unit using is_valid_temperature_unit()
    # TODO: Call convert_temperature(value, from_unit, to_unit)
    # TODO: Handle ValueError and return 400 Bad Request
    # TODO: Return ConvertResponse with result
    if not is_valid_temperature_unit(request.from_unit):
        raise HTTPException(status_code=400, detail=f"Invalid from_unit: {request.from_unit}")
    if not is_valid_temperature_unit(request.to_unit):
        raise HTTPException(status_code=400, detail=f"Invalid to_unit: {request.to_unit}")
    try:
        result = convert_temperature(request.value, request.from_unit, request.to_unit)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    return ConvertResponse(
        value=request.value,
        from_unit=request.from_unit,
        to_unit=request.to_unit,
        result=result
    )
