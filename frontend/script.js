function updateValue(id, value) {
    const display = document.getElementById(id);
    if (id === 'lstat-val') {
        display.textContent = value + '%';
    } else {
        display.textContent = value;
    }
}

async function predictPrice() {
    const btn = document.getElementById('predict-btn');
    const resultArea = document.getElementById('result-area');
    const priceDisplay = document.getElementById('price-display');
    const originalBtnText = btn.innerHTML;

    // Loading State
    btn.innerHTML = '<i class="fa-solid fa-spinner fa-spin"></i> Calculating...';
    btn.disabled = true;

    // Gather Inputs
    const rooms = parseFloat(document.getElementById('rooms').value);
    const lstat = parseFloat(document.getElementById('lstat').value);
    const crim = parseFloat(document.getElementById('crim').value);

    // Prepare Payload
    const payload = {
        CRIM: crim,
        RM: rooms,
        LSTAT: lstat
    };

    try {
        const response = await fetch('http://localhost:8000/predict', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(payload)
        });

        if (!response.ok) {
            throw new Error(`Server error: ${response.status}`);
        }

        const data = await response.json();
        const price = data.estimated_price_raw;
        const breakdown = data.breakdown;

        // Format Price
        const formatter = new Intl.NumberFormat('en-US', {
            style: 'currency',
            currency: 'USD',
            maximumFractionDigits: 0
        });

        priceDisplay.textContent = formatter.format(price);

        // Render Breakdown
        const breakdownArea = document.getElementById('breakdown-area');
        breakdownArea.innerHTML = '';

        // Helper to create row
        const createRow = (label, val) => {
            const isNeg = val < 0;
            const colorClass = isNeg ? 'impact-neg' : 'impact-pos';
            const sign = val > 0 ? '+' : '';
            return `
                <div class="breakdown-item">
                    <span>${label}</span>
                    <span class="${colorClass}">${sign}${formatter.format(val)}</span>
                </div>
            `;
        };

        breakdownArea.innerHTML += createRow('Rooms Bonus', breakdown['Rooms Bonus']);
        breakdownArea.innerHTML += createRow('Status Impact', breakdown['Status Impact']);
        breakdownArea.innerHTML += createRow('Crime Penalty', breakdown['Crime Penalty']);

        // Show Result
        resultArea.classList.add('visible');

        // Scroll to result ensures it is seen
        resultArea.scrollIntoView({ behavior: 'smooth', block: 'nearest' });

        // Debug
        console.log("Prediction displayed: " + formatter.format(price));

    } catch (error) {
        console.error("Prediction failed:", error);
        priceDisplay.textContent = "Error";
        alert("Failed to get prediction from AI. Is the backend running?");
    } finally {
        // Reset Button
        btn.innerHTML = originalBtnText;
        btn.disabled = false;
    }
}
