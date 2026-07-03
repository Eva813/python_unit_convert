# Unit Converter Web Application - Technical Specification

**Version**: 1.0  
**Date**: 2026-07-02  
**Status**: For Implementation  
**Technology Stack**: FastAPI + Jinja2 + HTML/CSS  

---

## 1. Executive Summary

A simple web application that converts between different units of measurement:
- **Length**: mm, cm, m, km, in, ft, yd, mi
- **Weight**: mg, g, kg, oz, lb
- **Temperature**: C, F, K

Users input a value, select source and target units, and view the converted result. No database required.

---

## 2. Technology Stack

| Component | Technology |
|-----------|-----------|
| Backend Framework | FastAPI |
| Web Server | Uvicorn |
| Templating | Jinja2 |
| Frontend | HTML + CSS |
| Language | Python 3.9+ |

---

## 3. Project Structure

```
python-unit-convert/
├── main.py
├── requirements.txt
├── app/
│   ├── __init__.py
│   ├── converters.py
│   └── routes.py
├── templates/
│   ├── base.html
│   ├── length.html
│   ├── weight.html
│   └── temperature.html
├── static/
│   └── css/
│       └── style.css
├── SPEC.md (this file)
└── intro.md
```

---

## 4. Conversion Specifications

### 4.1 Length Conversion

| Unit | Symbol | Base Unit (meters) |
|------|--------|-------------------|
| Millimeter | mm | 0.001 |
| Centimeter | cm | 0.01 |
| Meter | m | 1.0 |
| Kilometer | km | 1000 |
| Inch | in | 0.0254 |
| Foot | ft | 0.3048 |
| Yard | yd | 0.9144 |
| Mile | mi | 1609.34 |

**Conversion Formula**: `target_value = source_value * (source_base / target_base)`

### 4.2 Weight Conversion

| Unit | Symbol | Base Unit (grams) |
|------|--------|-------------------|
| Milligram | mg | 0.001 |
| Gram | g | 1.0 |
| Kilogram | kg | 1000 |
| Ounce | oz | 28.3495 |
| Pound | lb | 453.592 |

**Conversion Formula**: `target_value = source_value * (source_base / target_base)`

### 4.3 Temperature Conversion

| Unit | Symbol |
|------|--------|
| Celsius | C |
| Fahrenheit | F |
| Kelvin | K |

**Conversion Logic**:
1. Convert source → Kelvin
   - C to K: `value + 273.15`
   - F to K: `(value - 32) × 5/9 + 273.15`
   - K to K: `value`

2. Convert Kelvin → target
   - K to C: `value - 273.15`
   - K to F: `(value - 273.15) × 9/5 + 32`
   - K to K: `value`

---

## 5. API Specification

### 5.1 GET /

**Description**: Home page  
**Response**: HTML home page with navigation  
**Status Code**: 200 OK

### 5.2 GET /length

**Description**: Length conversion form page  
**Response**:
```html
- Form with:
  - Input: value (type="number", step="0.01")
  - Select: from_unit (mm, cm, m, km, in, ft, yd, mi)
  - Select: to_unit (mm, cm, m, km, in, ft, yd, mi)
  - Button: Convert (submit)
  - Result display area (hidden until form submitted)
```
**Status Code**: 200 OK

### 5.3 GET /weight

**Description**: Weight conversion form page  
**Response**:
```html
- Form with:
  - Input: value (type="number", step="0.01")
  - Select: from_unit (mg, g, kg, oz, lb)
  - Select: to_unit (mg, g, kg, oz, lb)
  - Button: Convert (submit)
  - Result display area (hidden until form submitted)
```
**Status Code**: 200 OK

### 5.4 GET /temperature

**Description**: Temperature conversion form page  
**Response**:
```html
- Form with:
  - Input: value (type="number", step="0.01")
  - Select: from_unit (C, F, K)
  - Select: to_unit (C, F, K)
  - Button: Convert (submit)
  - Result display area (hidden until form submitted)
```
**Status Code**: 200 OK

### 5.5 POST /length

**Description**: Process length conversion  
**Form Fields**:
- `value` (float, required): Value to convert
- `from_unit` (string, required): Source unit symbol
- `to_unit` (string, required): Target unit symbol

**Response**: Re-render length.html with:
- Form values pre-filled
- Result displayed: `{value} {from_unit} = {converted_value} {to_unit}`

**Status Code**: 200 OK

**Error Handling**:
- Invalid unit → "Invalid unit selected"
- Non-numeric value → "Please enter a valid number"
- Missing fields → "All fields are required"

### 5.6 POST /weight

**Description**: Process weight conversion  
**Form Fields**:
- `value` (float, required)
- `from_unit` (string, required): mg, g, kg, oz, lb
- `to_unit` (string, required)

**Response**: Re-render weight.html with result  
**Status Code**: 200 OK

### 5.7 POST /temperature

**Description**: Process temperature conversion  
**Form Fields**:
- `value` (float, required)
- `from_unit` (string, required): C, F, K
- `to_unit` (string, required)

**Response**: Re-render temperature.html with result  
**Status Code**: 200 OK

**Additional Validation**: Kelvin ≥ 0

---

## 6. Backend Implementation

### 6.1 app/converters.py

Functions to implement:

```python
def convert_length(value: float, from_unit: str, to_unit: str) -> float:
    """Convert length. Returns result rounded to 2 decimal places."""

def convert_weight(value: float, from_unit: str, to_unit: str) -> float:
    """Convert weight. Returns result rounded to 2 decimal places."""

def convert_temperature(value: float, from_unit: str, to_unit: str) -> float:
    """Convert temperature. Returns result rounded to 2 decimal places."""

def is_valid_length_unit(unit: str) -> bool:
    """Validate length unit."""

def is_valid_weight_unit(unit: str) -> bool:
    """Validate weight unit."""

def is_valid_temperature_unit(unit: str) -> bool:
    """Validate temperature unit."""
```

**Precision**: All results rounded to 2 decimal places

### 6.2 app/routes.py

Implement FastAPI router with:
- GET /length, /weight, /temperature (serve forms)
- POST /length, /weight, /temperature (process conversions)
- Import and call converter functions
- Handle validation and errors

### 6.3 main.py

```python
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI(title="Unit Converter")
templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name="static")
# Include routes
```

---

## 7. Frontend Specification

### 7.1 HTML Structure

**base.html**:
- DOCTYPE HTML5
- Charset UTF-8
- CSS link: `/static/css/style.css`
- Navigation menu with links to /length, /weight, /temperature
- Content block for child templates

**length.html, weight.html, temperature.html**:
- Page title (h1)
- Form: method="POST", action=current page
- Input field: name="value", type="number", step="0.01", required
- Select: name="from_unit", options pre-populated
- Select: name="to_unit", options pre-populated
- Submit button: "Convert"
- Result display: Hidden until result exists, format: "X unit = Y unit"
- Error display: Hidden until error exists, show in red

### 7.2 CSS Styling

**Requirements**:
- Professional, clean design
- Mobile-responsive
- Input/select: Padding, border, focus state
- Button: Hover state, cursor pointer
- Result: Highlighted background, larger font
- Errors: Red text
- Navigation: Clear, visible links

---

## 8. Acceptance Criteria

### Feature: Length Conversion
- [ ] User can input value on /length
- [ ] User can select from 8 length units
- [ ] User can select to 8 length units
- [ ] POST /length displays correct result
- [ ] Result accurate to ±0.01
- [ ] Form values persist after submission
- [ ] Invalid unit shows error
- [ ] Non-numeric input shows error

### Feature: Weight Conversion
- [ ] User can input value on /weight
- [ ] User can select from 5 weight units
- [ ] User can select to 5 weight units
- [ ] POST /weight displays correct result
- [ ] Result accurate to ±0.01
- [ ] Form values persist after submission
- [ ] Invalid unit shows error
- [ ] Non-numeric input shows error

### Feature: Temperature Conversion
- [ ] User can input value on /temperature
- [ ] User can select from 3 temperature units
- [ ] User can select to 3 temperature units
- [ ] POST /temperature displays correct result
- [ ] Result accurate to ±0.01
- [ ] Kelvin validation: ≥ 0
- [ ] Form values persist after submission
- [ ] Invalid unit shows error
- [ ] Non-numeric input shows error

### Feature: UI/UX
- [ ] Navigation visible on all pages
- [ ] Navigation links functional
- [ ] UI is responsive
- [ ] Results clearly visible
- [ ] Errors clearly visible (red)

---

## 9. Testing Specification

### Unit Tests (test_converters.py)

```
Length:
- 10 mm = 1 cm
- 100 cm = 1 m
- 1000 m = 1 km
- 12 in = 1 ft
- 1 mi ≈ 1.609 km

Weight:
- 1000 mg = 1 g
- 1000 g = 1 kg
- 16 oz ≈ 1 lb
- 2.205 lb ≈ 1 kg

Temperature:
- 0 C = 32 F
- 32 F = 0 C
- 0 C = 273.15 K
- 273.15 K = 0 C
```

### Integration Tests
- [ ] GET /length returns 200 with form
- [ ] GET /weight returns 200 with form
- [ ] GET /temperature returns 200 with form
- [ ] POST /length with valid data works
- [ ] POST /weight with valid data works
- [ ] POST /temperature with valid data works
- [ ] Invalid submission shows error

---

## 10. Non-Functional Requirements

- **Performance**: Conversions complete in <100ms
- **Accuracy**: Conversions accurate to 2 decimal places
- **Usability**: No JavaScript required; simple, intuitive
- **Maintainability**: Code organized in modules
- **Scalability**: Single-user app (not required)

---

## 11. Dependencies

```
fastapi==0.104.0
uvicorn[standard]==0.24.0
jinja2==3.1.2
```

---

## 12. Running the Application

```bash
# Install dependencies
pip install -r requirements.txt

# Run server
uvicorn main:app --reload

# Access
http://localhost:8000
```

---

## 13. Implementation Checklist

### Phase 1: Setup
- [ ] Create project structure
- [ ] Create requirements.txt
- [ ] Initialize FastAPI app

### Phase 2: Converter Logic
- [ ] Implement converter functions
- [ ] Write unit tests
- [ ] Validate conversions

### Phase 3: Backend Routes
- [ ] Implement 6 endpoints
- [ ] Add form validation
- [ ] Add error handling

### Phase 4: Frontend
- [ ] Create HTML templates
- [ ] Create CSS styling
- [ ] Test responsiveness

### Phase 5: Integration & Testing
- [ ] Run integration tests
- [ ] Manual end-to-end testing
- [ ] Server startup verification

---

**End of Specification**
