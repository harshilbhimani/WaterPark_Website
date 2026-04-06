// Dynamic Waterpark JS
document.addEventListener('DOMContentLoaded', function() {
    // Particles.js water bubbles
    if (particlesJS) {
        particlesJS('particles-js', {
            particles: {
                number: { value: 80 },
                color: { value: ['#00bcd4', '#00796b', '#00e5ff'] },
                shape: { type: 'circle' },
                opacity: { value: 0.5, random: true },
                size: { value: 3, random: true },
                move: { speed: 1, direction: 'bottom', random: true }
            },
            interactivity: { detect_on: 'canvas', events: { onclick: { enable: true } } }
        });
    }

    // Hero slider
    const slides = document.querySelectorAll('.slide');
    let currentSlide = 0;
    setInterval(() => {
        slides[currentSlide].classList.remove('active');
        currentSlide = (currentSlide + 1) % slides.length;
        slides[currentSlide].classList.add('active');
    }, 4000);

    // Live crowd updates
    function updateCrowd() {
        fetch('/crowd')
            .then(res => res.json())
            .then(data => {
                data.forEach((ride, i) => {
                    const bar = document.querySelector(`[data-crowd="${i+1}"]`) || document.querySelector(`.crowd-bar:nth-child(${i+1})`);
                    const text = document.getElementById(`crowd-${i+1}`) || document.querySelectorAll('.crowd-text')[i];
                    if (bar) bar.style.setProperty('--crowd', ride.crowd + '%');
                    if (text) text.textContent = ride.crowd + '%';
                });
            });
    }
    setInterval(updateCrowd, 10000); // Update every 10s
    document.getElementById('refresh-crowd')?.addEventListener('click', updateCrowd);

    // Tickets dynamic total
    const form = document.getElementById('booking-form');
    if (form) {
        const updateTotal = () => {
            const adults = parseInt(form.adults.value) || 0;
            const children = parseInt(form.children.value) || 0;
            const totalEl = document.getElementById('total-display');
            totalEl.textContent = `$${adults*30 + children*20}.00`;
        };
        form.addEventListener('input', updateTotal);
        // AJAX submit simulation
        form.addEventListener('submit', function(e) {
            e.preventDefault();
            // Simulate SMS success
            document.getElementById('booking-success').style.display = 'block';
            setTimeout(() => location.reload(), 2000);
        });
    }

    // Emergency modal/alert
    document.querySelectorAll('.btn-emergency').forEach(btn => {
        btn.addEventListener('click', (e) => {
            e.preventDefault();
            const audio = new Audio('data:audio/wav;base64,Ukl...'); // Siren sim
            alert('🚨 Emergency activated! Help arriving.');
        });
    });

    // Map interactions
    document.querySelectorAll('#map-container svg circle').forEach(circle => {
        circle.addEventListener('click', function() {
            alert(`Clicked ${this.nextSibling.textContent.trim()} - ${this.nextSibling.nextSibling.textContent.trim()}`);
        });
    });

    // Smooth scroll & animations
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            document.querySelector(this.getAttribute('href')).scrollIntoView({ behavior: 'smooth' });
        });
    });
});
