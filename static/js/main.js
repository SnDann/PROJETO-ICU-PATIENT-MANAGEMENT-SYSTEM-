// ==================== Main JavaScript ====================

document.addEventListener('DOMContentLoaded', function() {
    // Auto-hide alerts after 5 seconds
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(alert => {
        setTimeout(() => {
            alert.style.opacity = '0';
            alert.style.transition = 'opacity 0.3s ease';
            setTimeout(() => {
                alert.style.display = 'none';
            }, 300);
        }, 5000);
    });

    // Add active class to current nav link
    const currentPath = window.location.pathname;
    const navLinks = document.querySelectorAll('.nav-links a');
    navLinks.forEach(link => {
        if (link.getAttribute('href') === currentPath) {
            link.style.borderBottom = '2px solid white';
            link.style.paddingBottom = '0.5rem';
        }
    });
});

// Format blood pressure input
function formatBloodPressure(input) {
    let value = input.value.replace(/[^0-9/]/g, '');
    
    if (!value.includes('/')) {
        const parts = value.match(/(\d{1,3})?(\d{1,2})?/);
        if (parts && parts[1]) {
            if (value.length > 3) {
                value = parts[1] + '/' + parts[2];
            }
        }
    }
    
    input.value = value;
}

// Real-time validation for vitals
function validateVitals() {
    const heartRate = document.getElementById('heart_rate');
    const temperature = document.getElementById('temperature');
    const oxygenSat = document.getElementById('oxygen_saturation');
    const respiratoryRate = document.getElementById('respiratory_rate');

    if (heartRate) {
        heartRate.addEventListener('change', function() {
            const val = parseInt(this.value);
            if (val > 120) {
                console.warn('Frequência cardíaca elevada');
            }
        });
    }

    if (oxygenSat) {
        oxygenSat.addEventListener('change', function() {
            const val = parseInt(this.value);
            if (val < 90) {
                console.warn('Saturação de O₂ baixa - ALERTA CRÍTICO');
            }
        });
    }
}

// Call validation on page load
validateVitals();

// Fetch alerts via API (optional polling)
function checkAlertsAPI() {
    fetch('/api/alerts')
        .then(response => response.json())
        .then(data => {
            if (data.count > 0) {
                console.warn(`${data.count} alerta(s) crítico(s) detectado(s)`);
            }
        })
        .catch(error => console.error('Erro ao buscar alertas:', error));
}

// Check alerts every 30 seconds
setInterval(checkAlertsAPI, 30000);
