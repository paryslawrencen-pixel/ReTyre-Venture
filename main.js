document.addEventListener('DOMContentLoaded', () => {
    console.log('ReTyre site loaded');
    // Mobile menu toggle logic
    const menuBtn = document.querySelector('.mobile-menu-btn');
    const navLinks = document.querySelector('.nav-links');

    if (menuBtn && navLinks) {
        menuBtn.addEventListener('click', () => {
            navLinks.classList.toggle('active');
            menuBtn.classList.toggle('is-active');
        });
        
        // Close menu when clicking a link
        navLinks.querySelectorAll('a').forEach(link => {
            link.addEventListener('click', () => {
                navLinks.classList.remove('active');
                menuBtn.classList.remove('is-active');
            });
        });
    }

    // Risk Log Mobile Support (Tap to Reveal)
    const riskTrigger = document.querySelector('.risk-badge');
    if (riskTrigger) {
        riskTrigger.addEventListener('click', (e) => {
            if (window.innerWidth <= 900) {
                const log = document.querySelector('.hidden-risk-log');
                if (log) {
                    const isVisible = log.style.opacity === '1';
                    log.style.opacity = isVisible ? '0' : '1';
                    log.style.visibility = isVisible ? 'hidden' : 'visible';
                    log.style.transform = isVisible ? 'translateY(10px)' : 'translateY(15px)';
                    log.style.position = isVisible ? 'absolute' : 'relative';
                }
            }
        });
    }

    // Contact Form AJAX Handler
    const contactForm = document.getElementById('contactForm');
    const successMsg = document.getElementById('formSuccessMessage');
    const errorMsg = document.getElementById('formErrorMessage');

    if (contactForm) {
        contactForm.addEventListener('submit', function (e) {
            e.preventDefault();

            const formData = new FormData(contactForm);

            // Post to FormSubmit
            fetch("https://formsubmit.co/ajax/ParyslawrenceN@gmail.com", {
                method: "POST",
                headers: {
                    'Accept': 'application/json'
                },
                body: formData
            })
                .then(response => response.json())
                .then(data => {
                    console.log(data);
                    if (data.success === "false" || data.error) {
                        throw new Error(data.message || "Form submission failed");
                    }
                    contactForm.style.display = 'none';
                    successMsg.style.display = 'block';
                    errorMsg.style.display = 'none';
                })
                .catch(error => {
                    console.log(error);
                    errorMsg.style.display = 'block';
                    alert("Error: " + error.message + "\n\nIf testing locally, this might be a CORS issue. Please test on a live server or use the 'Live Server' extension.");
                });
        });
    }

    // ── Other Role Toggle ──
    const roleSelect = document.querySelector('select[name="role"]');
    const otherContainer = document.getElementById('otherRoleContainer');
    if (roleSelect && otherContainer) {
        roleSelect.addEventListener('change', function() {
            if (this.value === 'other') {
                otherContainer.style.display = 'block';
            } else {
                otherContainer.style.display = 'none';
            }
        });
    }

    // ── Interactive Pitch Deck ──
    const slides = document.querySelectorAll('.deck-slide');
    const prevBtn = document.getElementById('deckPrev');
    const nextBtn = document.getElementById('deckNext');
    const indicatorsContainer = document.getElementById('deckIndicators');

    if (slides.length && prevBtn && nextBtn) {
        let current = 0;

        // Build dot indicators
        slides.forEach((_, i) => {
            const dot = document.createElement('button');
            dot.className = 'deck-dot' + (i === 0 ? ' active' : '');
            dot.setAttribute('aria-label', 'Go to slide ' + (i + 1));
            dot.addEventListener('click', () => goTo(i));
            indicatorsContainer.appendChild(dot);
        });

        function goTo(index) {
            slides[current].classList.remove('active');
            indicatorsContainer.querySelectorAll('.deck-dot')[current].classList.remove('active');
            current = index;
            slides[current].classList.add('active');
            indicatorsContainer.querySelectorAll('.deck-dot')[current].classList.add('active');
            prevBtn.disabled = current === 0;
            nextBtn.disabled = current === slides.length - 1;
        }

        prevBtn.addEventListener('click', () => { if (current > 0) goTo(current - 1); });
        nextBtn.addEventListener('click', () => { if (current < slides.length - 1) goTo(current + 1); });

        // Keyboard navigation
        document.addEventListener('keydown', (e) => {
            const pitchSection = document.getElementById('pitch');
            const rect = pitchSection.getBoundingClientRect();
            const inView = rect.top < window.innerHeight && rect.bottom > 0;
            if (!inView) return;
            if (e.key === 'ArrowRight' && current < slides.length - 1) goTo(current + 1);
            if (e.key === 'ArrowLeft' && current > 0) goTo(current - 1);
        });

        // Initialise button states
        prevBtn.disabled = true;
    }
});

