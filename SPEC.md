# Unit Converter Web Application — Technical Specification

**Version**: 2.0
**Date**: 2026-07-08
**Status**: Implemented
**Architecture**: Frontend + Backend Separation (SPA)

---

## 1. Overview

A browser-based unit converter with three conversion categories: length, weight, and temperature. The frontend is a single-page application that communicates with a RESTful FastAPI backend via fetch requests. No database required.

---

## 2. Architecture

```
Browser (SPA)  ──fetch──>  FastAPI Backend (Port 8000)
       │
       └── static files served by Python HTTP server (Port 3000)
```

The frontend and backend are fully separated — they run on different ports and communicate solely through HTTP API calls.

---

## 3. Technology Stack

| Component | Technology |
|-----------|-----------|
| Backend Framework | FastAPI |
| Web Server | Uvicorn |
| Data Validation | Pydantic |
| Frontend | HTML + CSS + JavaScript (Fetch API) |
| Frontend Server | Python http.server |
| Language | Python 3.9+ |
| Package Manager | uv |

---

## 4. Project Structure

```
python-unit-convert/
├── backend/
│   ├── main.py                    FastAPI app entrypoint, CORS config
│   ├── app/
│   │   ├── __init__.py
│   │   ├── routes.py              API routes (GET/POST for each category)
│   │   └── converters.py          Conversion logic + unit definitions
│   ├── pyproject.toml
│   └── uv.lock
├── frontend/
│   ├── server.py                  Static file server (Python http.server)
│   ├── index.html                 SPA root page
│   ├── css/
│   │   └── style.css              Styling (responsive, gradient, cards)
│   └── js/
│       └── app.js                 SPA routing + API fetch calls
├── README.md
└── SPEC.md                        (this file)
```

---

## 5. Conversion Specifications

### 5.1 Length

| Unit | Symbol | Base (meters) |
|------|--------|--------------|
| Millimeter | mm | 0.001 |
| Centimeter | cm | 0.01 |
| Decimeter | dm | 0.1 |
| Meter | m | 1.0 |
| Kilometer | km | 1000.0 |
| Inch | in | 0.0254 |
| Foot | ft | 0.3048 |
| Yard | yd | 0.9144 |
| Mile | mi | 1609.344 |
| Nautical Mile | nmi | 1852.0 |

Formula: `target = value * (base[from] / base[to])`

### 5.2 Weight

| Unit | Symbol | Base (grams) |
|------|--------|-------------|
| Milligram | mg | 0.001 |
| Gram | g | 1.0 |
| Kilogram | kg | 1000.0 |
| Tonne | t | 1_000_000.0 |
| Ounce | oz | 28.349523 |
| Pound | lb | 453.59237 |
| Stone | st | 6350.293 |
| Short Ton | ton | 907_184.74 |

Formula: same as length (linear conversion via base unit).

### 5.3 Temperature

| Unit | Symbol |
|------|--------|
| Celsius | C |
| Fahrenheit | F |
| Kelvin | K |

Conversion uses Celsius as intermediate:

| Path | Formula |
|------|---------|
| C → F | `value * 9/5 + 32` |
| F → C | `(value - 32) * 5/9` |
| C → K | `value + 273.15` |
| K → C | `value - 273.15` |
| C → C | identity |

**Validation**: Kelvin must be ≥ 0 (absolute zero).

### 5.4 Precision

All conversion results are rounded to 2 decimal places.

---

## 6. API Specification

Base URL: `http://127.0.0.1:8000/api`

### 6.1 GET /api/{category}

Returns available units for the given category.

**Path parameters**: `length`, `weight`, `temperature`

**Response**:

```json
{
  "units": ["mm", "cm", "m", "km", "in", "ft", "yd", "mi", "nmi"]
}
```

### 6.2 POST /api/{category}

Converts a value between two units.

**Request body** (Pydantic model):

```json
{
  "value": 100,
  "from_unit": "m",
  "to_unit": "km"
}
```

**Response**:

```json
{
  "value": 100,
  "from_unit": "m",
  "to_unit": "km",
  "result": 0.1
}
```

**Validation rules**:
- `value` must be positive (`gt=0`)
- `from_unit` / `to_unit` must be valid symbols for the category
- Temperature: if either unit is Kelvin, value must be ≥ -273.15

**Error response** (422):

```json
{
  "detail": "Invalid unit: xxx"
}
```

---

## 7. Frontend Specification

### 7.1 SPA Structure

Single `index.html` with three "pages" toggled via JavaScript:
- Home (landing)
- Length Converter
- Weight Converter
- Temperature Converter

Navigation is handled client-side by showing/hiding sections (`display: none / block`).

### 7.2 Conversion Flow

1. User selects a category from the navigation
2. The corresponding form is displayed with unit dropdowns
3. User enters a value and clicks "Convert"
4. `app.js` sends a POST fetch request to the backend API
5. On success: result is displayed in a styled result box
6. On error: error message is displayed in a red error box

### 7.3 API Calls (app.js)

```javascript
fetch(`http://127.0.0.1:8000/api/${category}`, {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({ value, from_unit, to_unit })
})
```

---

## 8. Backend Implementation

### 8.1 `app/converters.py`

Defines unit constants and implements:

- `convert_length(value, from_unit, to_unit) -> float`
- `convert_weight(value, from_unit, to_unit) -> float`
- `convert_temperature(value, from_unit, to_unit) -> float`
- `is_valid_length_unit(unit) -> bool`
- `is_valid_weight_unit(unit) -> bool`
- `is_valid_temperature_unit(unit) -> bool`

All conversion functions raise `ValueError` on invalid units.

### 8.2 `app/routes.py`

FastAPI `APIRouter` with 6 endpoints:

| Method | Path | Handler |
|--------|------|---------|
| GET | `/api/length` | `get_length_units()` |
| GET | `/api/weight` | `get_weight_units()` |
| GET | `/api/temperature` | `get_temperature_units()` |
| POST | `/api/length` | `convert_length_endpoint()` |
| POST | `/api/weight` | `convert_weight_endpoint()` |
| POST | `/api/temperature` | `convert_temperature_endpoint()` |

Each POST handler validates units and returns `ConvertResponse` or raises `HTTPException(400)`.

### 8.3 `backend/main.py`

- Creates `FastAPI` app instance
- Configures `CORSMiddleware` (allow origin: `http://127.0.0.1:3000`)
- Includes router at `/api` prefix

---

## 9. Acceptance Criteria

### Feature: Length Conversion
- [x] User can view available length units from the API
- [x] POST /api/length returns correct conversion
- [x] Result accurate to ±0.01
- [x] Invalid unit returns 400 error

### Feature: Weight Conversion
- [x] User can view available weight units from the API
- [x] POST /api/weight returns correct conversion
- [x] Result accurate to ±0.01
- [x] Invalid unit returns 400 error

### Feature: Temperature Conversion
- [x] User can view available temperature units from the API
- [x] POST /api/temperature returns correct conversion
- [x] Result accurate to ±0.01
- [x] Kelvin validation: ≥ 0

### Feature: UI/UX
- [x] Navigation visible on all pages
- [x] Navigation links functional (SPA routing)
- [x] Results clearly visible in styled box
- [x] Errors clearly visible (red text)
- [x] Responsive design

---

## 10. Dependencies

Defined in `backend/pyproject.toml`:

```
fastapi>=0.104.0
uvicorn[standard]>=0.24.0
```

---

## 11. Running the Application

### Backend (Terminal 1)

```bash
cd backend
uv run uvicorn main:app --reload
```

Server starts on `http://127.0.0.1:8000`.

### Frontend (Terminal 2)

```bash
cd frontend
python server.py
```

Server starts on `http://127.0.0.1:3000`.

Open `http://127.0.0.1:3000` in a browser.

### API Docs

Access Swagger UI at `http://127.0.0.1:8000/docs`.
