// File: hotel/static/hotel/js/main.js

document.addEventListener('DOMContentLoaded', function () {

    // ===== PAGE LOADER =====
    const loader = document.getElementById('page-loader');
    if (loader) {
        window.addEventListener('load', function () {
            setTimeout(function () {
                loader.classList.add('hidden');
                setTimeout(() => { loader.style.display = 'none'; }, 800);
            }, 2400);
        });
    }

    // ===== NAVBAR SCROLL =====
    const navbar = document.getElementById('mainNavbar');
    if (navbar) {
        window.addEventListener('scroll', function () {
            if (window.scrollY > 60) {
                navbar.classList.add('scrolled');
            } else {
                navbar.classList.remove('scrolled');
            }
        });
    }

    // ===== SMOOTH SCROLLING =====
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                e.preventDefault();
                target.scrollIntoView({ behavior: 'smooth', block: 'start' });
            }
        });
    });

    // ===== TESTIMONIALS CAROUSEL =====
    const slides = document.querySelectorAll('.testimonial-slide');
    const dotsContainer = document.getElementById('testiDots');
    const prevBtn = document.getElementById('testiPrev');
    const nextBtn = document.getElementById('testiNext');
    let currentSlide = 0;
    let autoSlideInterval;

    if (slides.length > 0 && dotsContainer) {
        // Create dots
        slides.forEach((_, i) => {
            const dot = document.createElement('div');
            dot.className = 'testi-dot' + (i === 0 ? ' active' : '');
            dot.addEventListener('click', () => goToSlide(i));
            dotsContainer.appendChild(dot);
        });

        function goToSlide(n) {
            slides[currentSlide].classList.remove('active');
            dotsContainer.querySelectorAll('.testi-dot')[currentSlide].classList.remove('active');
            currentSlide = (n + slides.length) % slides.length;
            slides[currentSlide].classList.add('active');
            dotsContainer.querySelectorAll('.testi-dot')[currentSlide].classList.add('active');
        }

        function nextSlide() { goToSlide(currentSlide + 1); }
        function prevSlide() { goToSlide(currentSlide - 1); }

        if (nextBtn) nextBtn.addEventListener('click', () => { nextSlide(); resetAuto(); });
        if (prevBtn) prevBtn.addEventListener('click', () => { prevSlide(); resetAuto(); });

        function startAuto() { autoSlideInterval = setInterval(nextSlide, 5000); }
        function resetAuto() { clearInterval(autoSlideInterval); startAuto(); }
        startAuto();
    }

    // ===== STATS COUNTER =====
    const statNums = document.querySelectorAll('.stat-num');
    let statsStarted = false;

    function startCounters() {
        if (statsStarted) return;
        statsStarted = true;
        statNums.forEach(num => {
            const target = parseInt(num.getAttribute('data-target'));
            const duration = 2000;
            const step = target / (duration / 16);
            let current = 0;
            const timer = setInterval(() => {
                current += step;
                if (current >= target) {
                    current = target;
                    clearInterval(timer);
                }
                num.textContent = Math.floor(current) + (num.closest('.stat-item') && num.closest('.stat-item').querySelector('.stat-label') && num.closest('.stat-item').querySelector('.stat-label').textContent.includes('%') ? '' : '');
            }, 16);
        });
    }

    // ===== INTERSECTION OBSERVER =====
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('visible');
                if (entry.target.closest('.stats-section')) { startCounters(); }
            }
        });
    }, { threshold: 0.15 });

    document.querySelectorAll(
        '.room-card, .room-detail-card, .team-card, .dining-venue-card, .spa-treatment-card, .gallery-item, .location-card, .testimonial-card, .cic-item, .stat-item, .welcome-section .row, .section-title, .booking-bar'
    ).forEach(el => {
        el.style.opacity = '0';
        el.style.transform = 'translateY(30px)';
        el.style.transition = 'opacity 0.7s ease, transform 0.7s ease';
        observer.observe(el);
    });

    document.querySelectorAll('.visible').forEach(el => {
        el.style.opacity = '1';
        el.style.transform = 'translateY(0)';
    });

    // Re-observe for animation
    const animObserver = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.style.opacity = '1';
                entry.target.style.transform = 'translateY(0)';
                if (entry.target.closest('.stats-section')) { startCounters(); }
            }
        });
    }, { threshold: 0.1 });

    document.querySelectorAll(
        '.room-card, .room-detail-card, .team-card, .dining-venue-card, .spa-treatment-card, .gallery-item, .location-card, .cic-item, .stat-item'
    ).forEach(el => {
        el.style.opacity = '0';
        el.style.transform = 'translateY(30px)';
        el.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
        animObserver.observe(el);
    });

    // ===== BOOKING BAR DATE DEFAULTS =====
    const checkIn = document.getElementById('checkIn');
    const checkOut = document.getElementById('checkOut');
    if (checkIn && checkOut) {
        const today = new Date();
        const tomorrow = new Date(today);
        tomorrow.setDate(tomorrow.getDate() + 1);
        const dayAfter = new Date(today);
        dayAfter.setDate(dayAfter.getDate() + 2);

        const fmt = (d) => d.toISOString().split('T')[0];
        checkIn.value = fmt(tomorrow);
        checkIn.min = fmt(today);
        checkOut.value = fmt(dayAfter);

        checkIn.addEventListener('change', function () {
            const minOut = new Date(this.value);
            minOut.setDate(minOut.getDate() + 1);
            checkOut.min = fmt(minOut);
            if (checkOut.value <= this.value) { checkOut.value = fmt(minOut); }
        });
    }

    // ===== CONTACT FORM VALIDATION =====
    const contactForm = document.getElementById('contactForm');
    if (contactForm) {
        contactForm.addEventListener('submit', function (e) {
            let valid = true;

            const firstName = document.getElementById('firstName');
            const firstNameError = document.getElementById('firstNameError');
            if (firstName && firstName.value.trim().length < 2) {
                firstNameError.textContent = 'Please enter your first name.';
                firstName.style.borderColor = '#c0392b';
                valid = false;
            } else if (firstName) {
                if (firstNameError) firstNameError.textContent = '';
                firstName.style.borderColor = '';
            }

            const email = document.getElementById('emailField');
            const emailError = document.getElementById('emailError');
            const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
            if (email && !emailRegex.test(email.value.trim())) {
                if (emailError) emailError.textContent = 'Please enter a valid email address.';
                email.style.borderColor = '#c0392b';
                valid = false;
            } else if (email) {
                if (emailError) emailError.textContent = '';
                email.style.borderColor = '';
            }

            const message = document.getElementById('messageField');
            const messageError = document.getElementById('messageError');
            if (message && message.value.trim().length < 10) {
                if (messageError) messageError.textContent = 'Please enter a message of at least 10 characters.';
                message.style.borderColor = '#c0392b';
                valid = false;
            } else if (message) {
                if (messageError) messageError.textContent = '';
                message.style.borderColor = '';
            }

            if (!valid) { e.preventDefault(); }
        });
    }

    // ===== NAVBAR ACTIVE LINK =====
    const currentPath = window.location.pathname;
    document.querySelectorAll('.luxury-link').forEach(link => {
        if (link.getAttribute('href') === currentPath) {
            link.style.color = 'var(--gold)';
        }
    });

    // ===== GALLERY KEYBOARD NAVIGATION =====
    document.addEventListener('keydown', function (e) {
        if (e.key === 'Escape') {
            const lightbox = document.getElementById('lightbox');
            const lightboxBackdrop = document.getElementById('lightboxBackdrop');
            if (lightbox && lightbox.classList.contains('active')) {
                lightbox.classList.remove('active');
                if (lightboxBackdrop) lightboxBackdrop.classList.remove('active');
                document.body.style.overflow = '';
            }
        }
    });

    // ===== MOBILE NAVBAR CLOSE ON CLICK =====
    document.querySelectorAll('.luxury-link').forEach(link => {
        link.addEventListener('click', function () {
            const navbarCollapse = document.getElementById('navbarNav');
            if (navbarCollapse && navbarCollapse.classList.contains('show')) {
                const bsCollapse = new bootstrap.Collapse(navbarCollapse, { toggle: false });
                bsCollapse.hide();
            }
        });
    });

    // ===== PARALLAX ON HERO =====
    window.addEventListener('scroll', function () {
        const heroImg = document.querySelector('.hero-img');
        if (heroImg) {
            heroImg.style.transform = `scale(1) translateY(${window.scrollY * 0.15}px)`;
        }
    });

});