
// main.js - فایل اصلی جاوااسکریپت پروژه Django

document.addEventListener("DOMContentLoaded", function () {
    // ===== مدیریت پیام خوش آمدگویی =====
    const welcomeMessage = document.getElementById("welcome-message");
    if (welcomeMessage) {
        setTimeout(() => {
            welcomeMessage.style.opacity = 0;
            setTimeout(() => welcomeMessage.remove(), 500);
        }, 3000); // پس از ۳ ثانیه پیام ناپدید می‌شود
    }

    // ===== منو موبایل =====
    const menuToggle = document.getElementById("menu-toggle");
    const navMenu = document.getElementById("nav-menu");
    if (menuToggle && navMenu) {
        menuToggle.addEventListener("click", () => {
            navMenu.classList.toggle("active");
        });
    }

    // ===== تغییر کلاس نوار ناوبری هنگام اسکرول =====
    const navbar = document.querySelector(".navbar");
    window.addEventListener("scroll", () => {
        if (window.scrollY > 50) {
            navbar.classList.add("scrolled");
        } else {
            navbar.classList.remove("scrolled");
        }
    });

    // ===== انیمیشن عناصر هنگام ورود به ویو =====
    const animatedElements = document.querySelectorAll(".animate-on-scroll");
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add("visible");
                observer.unobserve(entry.target);
            }
        });
    }, { threshold: 0.1 });

    animatedElements.forEach(el => observer.observe(el));

    // ===== نمونه AJAX برای فرم‌ها =====
    const contactForm = document.getElementById("contact-form");
    if (contactForm) {
        contactForm.addEventListener("submit", function (e) {
            e.preventDefault();
            const formData = new FormData(contactForm);

            fetch(contactForm.action, {
                method: "POST",
                body: formData,
                headers: {
                    "X-Requested-With": "XMLHttpRequest",
                    "X-CSRFToken": getCSRFToken(),
                },
            })
            .then(response => response.json())
            .then(data => {
                alert(data.message || "ارسال شد!");
                contactForm.reset();
            })
            .catch(error => console.error("Error:", error));
        });
    }

    // ===== تابع کمکی برای گرفتن CSRF token =====
    function getCSRFToken() {
        const cookieValue = document.cookie.match('(^|;)\\s*csrftoken\\s*=\\s*([^;]+)');
        return cookieValue ? cookieValue.pop() : '';
    }

});