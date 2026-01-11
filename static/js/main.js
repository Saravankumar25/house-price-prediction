// Form and UI Handling
const form = document.getElementById('predictionForm');
const loadingSpinner = document.getElementById('loadingSpinner');
const resultSection = document.getElementById('resultSection');
const errorSection = document.getElementById('errorSection');

// Form submission handler
form.addEventListener('submit', async (e) => {
    e.preventDefault();
    
    // Get form data
    const formData = {
        area_type: document.getElementById('area_type').value,
        location: document.getElementById('location').value,
        size: document.getElementById('size').value,
        total_sqft: document.getElementById('total_sqft').value,
        bath: document.getElementById('bath').value,
        balcony: document.getElementById('balcony').value
    };
    
    // Validate all fields are filled
    for (let key in formData) {
        if (!formData[key] || formData[key] === '') {
            showError('Please fill in all fields');
            return;
        }
    }
    
    // Show loading state
    showLoading();
    
    try {
        // Make API request
        const response = await fetch('/predict', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(formData)
        });
        
        const data = await response.json();
        
        if (response.ok && data.success) {
            // Show success result
            showResult(data);
        } else {
            // Show error
            showError(data.error || 'Prediction failed. Please try again.');
        }
    } catch (error) {
        console.error('Error:', error);
        showError('Network error. Please check your connection and try again.');
    }
});

// Show loading spinner
function showLoading() {
    form.classList.add('hidden');
    resultSection.classList.add('hidden');
    errorSection.classList.add('hidden');
    loadingSpinner.classList.remove('hidden');
}

// Show result
function showResult(data) {
    loadingSpinner.classList.add('hidden');
    resultSection.classList.remove('hidden');
    
    // Format price in Indian numbering system (Lakhs)
    const price = data.prediction;
    const formattedPrice = price.toFixed(2);
    
    // Update result display
    document.getElementById('predictedPrice').textContent = formattedPrice;
    document.getElementById('resultLocation').textContent = data.input.location;
    document.getElementById('resultSize').textContent = data.input.size;
    document.getElementById('resultArea').textContent = `${data.input.total_sqft} sq ft`;
    
    // Add animation class
    resultSection.style.animation = 'slideUp 0.5s ease-out';
}

// Show error
function showError(message) {
    loadingSpinner.classList.add('hidden');
    form.classList.add('hidden');
    errorSection.classList.remove('hidden');
    
    document.getElementById('errorMessage').textContent = message;
    
    // Add animation
    errorSection.style.animation = 'slideUp 0.5s ease-out';
}

// Reset form and show it again
function resetForm() {
    form.reset();
    form.classList.remove('hidden');
    resultSection.classList.add('hidden');
    errorSection.classList.add('hidden');
    loadingSpinner.classList.add('hidden');
    
    // Scroll to top
    window.scrollTo({
        top: 0,
        behavior: 'smooth'
    });
}

// Add input validation feedback
const inputs = document.querySelectorAll('input, select');
inputs.forEach(input => {
    input.addEventListener('blur', function() {
        if (this.hasAttribute('required') && !this.value) {
            this.style.borderColor = 'var(--error)';
        } else {
            this.style.borderColor = 'rgba(255, 255, 255, 0.1)';
        }
    });
    
    input.addEventListener('focus', function() {
        this.style.borderColor = 'var(--primary-light)';
    });
});

// Add number input validation for total_sqft
const sqftInput = document.getElementById('total_sqft');
sqftInput.addEventListener('input', function() {
    if (this.value < 0) {
        this.value = 0;
    }
});

// Smooth scroll behavior
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({
                behavior: 'smooth'
            });
        }
    });
});

// Console greeting
console.log('%c🏠 House Price Predictor', 'font-size: 24px; font-weight: bold; color: #8a2be2;');
console.log('%cPowered by Machine Learning', 'font-size: 14px; color: #666;');
