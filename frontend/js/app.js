// Configuration
const API_BASE_URL = 'http://127.0.0.1:8000/api';

// Page Navigation
function showPage(pageId) {
    // Hide all pages
    document.querySelectorAll('.page').forEach(page => {
        page.classList.remove('active');
    });

    // Show selected page
    const selectedPage = document.getElementById(pageId);
    if (selectedPage) {
        selectedPage.classList.add('active');
    }
}

// ==================== Length Conversion ====================
async function convertLength(event) {
    event.preventDefault();

    const value = parseFloat(document.getElementById('lengthValue').value);
    const fromUnit = document.getElementById('lengthFromUnit').value;
    const toUnit = document.getElementById('lengthToUnit').value;

    try {
        const response = await fetch(`${API_BASE_URL}/length`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                value: value,
                from_unit: fromUnit,
                to_unit: toUnit
            })
        });

        if (!response.ok) {
            const error = await response.json();
            displayLengthError(error.detail || 'Conversion failed');
            return;
        }

        const data = await response.json();
        displayLengthResult(data);
    } catch (error) {
        displayLengthError(`Error: ${error.message}`);
    }
}

function displayLengthResult(data) {
    const resultBox = document.getElementById('lengthResult');
    const resultText = document.getElementById('lengthResultText');
    const errorBox = document.getElementById('lengthError');

    errorBox.style.display = 'none';
    resultText.textContent = `${data.value} ${data.from_unit} = ${data.result.toFixed(2)} ${data.to_unit}`;
    resultBox.style.display = 'block';
}

function displayLengthError(message) {
    const errorBox = document.getElementById('lengthError');
    const errorText = document.getElementById('lengthErrorText');
    const resultBox = document.getElementById('lengthResult');

    resultBox.style.display = 'none';
    errorText.textContent = message;
    errorBox.style.display = 'block';
}

// ==================== Weight Conversion ====================
async function convertWeight(event) {
    event.preventDefault();

    const value = parseFloat(document.getElementById('weightValue').value);
    const fromUnit = document.getElementById('weightFromUnit').value;
    const toUnit = document.getElementById('weightToUnit').value;

    try {
        const response = await fetch(`${API_BASE_URL}/weight`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                value: value,
                from_unit: fromUnit,
                to_unit: toUnit
            })
        });

        if (!response.ok) {
            const error = await response.json();
            displayWeightError(error.detail || 'Conversion failed');
            return;
        }

        const data = await response.json();
        displayWeightResult(data);
    } catch (error) {
        displayWeightError(`Error: ${error.message}`);
    }
}

function displayWeightResult(data) {
    const resultBox = document.getElementById('weightResult');
    const resultText = document.getElementById('weightResultText');
    const errorBox = document.getElementById('weightError');

    errorBox.style.display = 'none';
    resultText.textContent = `${data.value} ${data.from_unit} = ${data.result.toFixed(2)} ${data.to_unit}`;
    resultBox.style.display = 'block';
}

function displayWeightError(message) {
    const errorBox = document.getElementById('weightError');
    const errorText = document.getElementById('weightErrorText');
    const resultBox = document.getElementById('weightResult');

    resultBox.style.display = 'none';
    errorText.textContent = message;
    errorBox.style.display = 'block';
}

// ==================== Temperature Conversion ====================
async function convertTemperature(event) {
    event.preventDefault();

    const value = parseFloat(document.getElementById('temperatureValue').value);
    const fromUnit = document.getElementById('temperatureFromUnit').value;
    const toUnit = document.getElementById('temperatureToUnit').value;

    try {
        const response = await fetch(`${API_BASE_URL}/temperature`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                value: value,
                from_unit: fromUnit,
                to_unit: toUnit
            })
        });

        if (!response.ok) {
            const error = await response.json();
            displayTemperatureError(error.detail || 'Conversion failed');
            return;
        }

        const data = await response.json();
        displayTemperatureResult(data);
    } catch (error) {
        displayTemperatureError(`Error: ${error.message}`);
    }
}

function displayTemperatureResult(data) {
    const resultBox = document.getElementById('temperatureResult');
    const resultText = document.getElementById('temperatureResultText');
    const errorBox = document.getElementById('temperatureError');

    errorBox.style.display = 'none';
    resultText.textContent = `${data.value}° ${data.from_unit} = ${data.result.toFixed(2)}° ${data.to_unit}`;
    resultBox.style.display = 'block';
}

function displayTemperatureError(message) {
    const errorBox = document.getElementById('temperatureError');
    const errorText = document.getElementById('temperatureErrorText');
    const resultBox = document.getElementById('temperatureResult');

    resultBox.style.display = 'none';
    errorText.textContent = message;
    errorBox.style.display = 'block';
}

// Initialize - Show home page on load
document.addEventListener('DOMContentLoaded', function() {
    showPage('home');
});
