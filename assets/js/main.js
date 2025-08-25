/**
 * Kontextlora Gaming Hub - Main JavaScript
 * Handles core website functionality and interactivity
 */

(function() {
    'use strict';

    // DOM elements
    let hamburger, navMenu, backToTopBtn;
    
    // Initialize when DOM is loaded
    document.addEventListener('DOMContentLoaded', function() {
        initializeElements();
        initializeNavigation();
        initializeSmoothScroll();
        initializeBackToTop();
        detectWebPSupport();
        initializeLazyLoading();
        initializeFormHandling();
        initializeAnimations();
        
        // Performance and analytics
        trackPageLoad();
        initializePerformanceMonitoring();
        
        console.log('Kontextlora Gaming Hub initialized successfully');
    });

    /**
     * Initialize DOM element references
     */
    function initializeElements() {
        hamburger = document.querySelector('.hamburger');
        navMenu = document.querySelector('.nav-menu');
        
        // Create back to top button if it doesn't exist
        if (!document.querySelector('.back-to-top')) {
            createBackToTopButton();
        }
        backToTopBtn = document.querySelector('.back-to-top');
    }

    /**
     * Initialize mobile navigation functionality
     */
    function initializeNavigation() {
        if (!hamburger || !navMenu) return;

        // Toggle mobile menu
        hamburger.addEventListener('click', function(e) {
            e.preventDefault();
            toggleMobileMenu();
        });

        // Close menu when clicking on menu items
        const navLinks = navMenu.querySelectorAll('a');
        navLinks.forEach(function(link) {
            link.addEventListener('click', function() {
                closeMobileMenu();
            });
        });

        // Close menu when clicking outside
        document.addEventListener('click', function(e) {
            if (!hamburger.contains(e.target) && !navMenu.contains(e.target)) {
                closeMobileMenu();
            }
        });

        // Handle escape key
        document.addEventListener('keydown', function(e) {
            if (e.key === 'Escape' && navMenu.classList.contains('active')) {
                closeMobileMenu();
            }
        });
    }

    /**
     * Toggle mobile menu visibility
     */
    function toggleMobileMenu() {
        hamburger.classList.toggle('active');
        navMenu.classList.toggle('active');
        
        // Prevent body scroll when menu is open
        document.body.style.overflow = navMenu.classList.contains('active') ? 'hidden' : '';
        
        // Update ARIA attributes for accessibility
        const isExpanded = navMenu.classList.contains('active');
        hamburger.setAttribute('aria-expanded', isExpanded);
        
        // Track menu interactions
        if (typeof gtag !== 'undefined') {
            gtag('event', 'navigation_toggle', {
                'event_category': 'UI',
                'action': isExpanded ? 'open' : 'close'
            });
        }
    }

    /**
     * Close mobile menu
     */
    function closeMobileMenu() {
        hamburger.classList.remove('active');
        navMenu.classList.remove('active');
        document.body.style.overflow = '';
        hamburger.setAttribute('aria-expanded', 'false');
    }

    /**
     * Initialize smooth scrolling for anchor links
     */
    function initializeSmoothScroll() {
        const anchorLinks = document.querySelectorAll('a[href^="#"]');
        
        anchorLinks.forEach(function(link) {
            link.addEventListener('click', function(e) {
                const href = this.getAttribute('href');
                
                // Skip empty or just hash links
                if (href === '#' || href === '') return;
                
                const targetElement = document.querySelector(href);
                if (targetElement) {
                    e.preventDefault();
                    smoothScrollTo(targetElement);
                    
                    // Close mobile menu if open
                    closeMobileMenu();
                }
            });
        });
    }

    /**
     * Smooth scroll to element
     */
    function smoothScrollTo(element) {
        const headerHeight = document.querySelector('.site-header')?.offsetHeight || 0;
        const targetPosition = element.offsetTop - headerHeight - 20;
        
        window.scrollTo({
            top: targetPosition,
            behavior: 'smooth'
        });

        // Track scroll events
        if (typeof gtag !== 'undefined') {
            gtag('event', 'scroll_to_section', {
                'event_category': 'Navigation',
                'section_id': element.id || 'unknown'
            });
        }
    }

    /**
     * Create back to top button
     */
    function createBackToTopButton() {
        const button = document.createElement('button');
        button.className = 'back-to-top';
        button.innerHTML = '�';
        button.setAttribute('aria-label', 'Back to top');
        button.setAttribute('title', 'Back to top');
        document.body.appendChild(button);
    }

    /**
     * Initialize back to top functionality
     */
    function initializeBackToTop() {
        if (!backToTopBtn) return;

        // Show/hide button based on scroll position
        window.addEventListener('scroll', throttle(function() {
            if (window.pageYOffset > 500) {
                backToTopBtn.classList.add('visible');
            } else {
                backToTopBtn.classList.remove('visible');
            }
        }, 100));

        // Scroll to top when clicked
        backToTopBtn.addEventListener('click', function() {
            window.scrollTo({
                top: 0,
                behavior: 'smooth'
            });

            // Track back to top usage
            if (typeof gtag !== 'undefined') {
                gtag('event', 'back_to_top', {
                    'event_category': 'UI',
                    'scroll_position': window.pageYOffset
                });
            }
        });
    }

    /**
     * Initialize lazy loading for images
     */
    function initializeLazyLoading() {
        // Use Intersection Observer if supported
        if ('IntersectionObserver' in window) {
            const imageObserver = new IntersectionObserver(function(entries, observer) {
                entries.forEach(function(entry) {
                    if (entry.isIntersecting) {
                        const img = entry.target;
                        loadImage(img);
                        observer.unobserve(img);
                    }
                });
            }, {
                rootMargin: '50px 0px',
                threshold: 0.01
            });

            // Observe all images with loading="lazy"
            const lazyImages = document.querySelectorAll('img[loading="lazy"]');
            lazyImages.forEach(function(img) {
                imageObserver.observe(img);
            });
        } else {
            // Fallback for older browsers
            const lazyImages = document.querySelectorAll('img[loading="lazy"]');
            lazyImages.forEach(loadImage);
        }
    }

    /**
     * Load image and handle errors
     */
    function loadImage(img) {
        if (img.dataset.loaded) return;

        const originalSrc = img.src || img.dataset.src;
        if (!originalSrc) return;

        img.addEventListener('load', function() {
            img.classList.add('loaded');
        });

        img.addEventListener('error', function() {
            img.classList.add('error');
            // Fallback to placeholder or hide image
            img.style.display = 'none';
            console.warn('Failed to load image:', originalSrc);
        });

        if (img.dataset.src) {
            img.src = img.dataset.src;
            img.removeAttribute('data-src');
        }

        img.dataset.loaded = 'true';
    }

    /**
     * Detect WebP support and add class to document
     */
    function detectWebPSupport() {
        if (!window.Modernizr) {
            // Manual WebP detection if Modernizr is not available
            const webP = new Image();
            webP.onload = webP.onerror = function() {
                if (webP.height === 2) {
                    document.documentElement.classList.add('webp');
                } else {
                    document.documentElement.classList.add('no-webp');
                }
            };
            webP.src = 'data:image/webp;base64,UklGRjoAAABXRUJQVlA4IC4AAACyAgCdASoCAAIALmk0mk0iIiIiIgBoSygABc6WWgAA/veff/0PP8bA//LwYAAA';
        }
    }

    /**
     * Add responsive image source selection based on viewport
     */
    function optimizeImageSources() {
        const images = document.querySelectorAll('img[data-srcset]');
        images.forEach(function(img) {
            const srcset = img.dataset.srcset;
            const sizes = img.dataset.sizes || '100vw';
            
            if (srcset && img.classList.contains('loaded')) {
                img.srcset = srcset;
                img.sizes = sizes;
            }
        });
    }

    /**
     * Preload critical images for better perceived performance
     */
    function preloadCriticalImages() {
        const criticalImages = document.querySelectorAll('img[data-critical="true"]');
        criticalImages.forEach(function(img) {
            const preloadLink = document.createElement('link');
            preloadLink.rel = 'preload';
            preloadLink.as = 'image';
            preloadLink.href = img.src || img.dataset.src;
            document.head.appendChild(preloadLink);
        });
    }

    /**
     * Initialize form handling
     */
    function initializeFormHandling() {
        const forms = document.querySelectorAll('form');
        
        forms.forEach(function(form) {
            // Add validation styling
            form.addEventListener('submit', function(e) {
                if (!validateForm(form)) {
                    e.preventDefault();
                }
            });

            // Real-time validation
            const inputs = form.querySelectorAll('input, textarea, select');
            inputs.forEach(function(input) {
                input.addEventListener('blur', function() {
                    validateField(input);
                });
                
                input.addEventListener('input', function() {
                    if (input.classList.contains('error')) {
                        validateField(input);
                    }
                });
            });
        });
    }

    /**
     * Validate entire form
     */
    function validateForm(form) {
        const inputs = form.querySelectorAll('input[required], textarea[required], select[required]');
        let isValid = true;

        inputs.forEach(function(input) {
            if (!validateField(input)) {
                isValid = false;
            }
        });

        return isValid;
    }

    /**
     * Validate individual field
     */
    function validateField(field) {
        const value = field.value.trim();
        const type = field.type;
        let isValid = true;
        let errorMessage = '';

        // Remove existing error styling
        field.classList.remove('error');
        const existingError = field.parentNode.querySelector('.field-error');
        if (existingError) {
            existingError.remove();
        }

        // Check required fields
        if (field.hasAttribute('required') && !value) {
            isValid = false;
            errorMessage = 'This field is required';
        }
        // Email validation
        else if (type === 'email' && value && !isValidEmail(value)) {
            isValid = false;
            errorMessage = 'Please enter a valid email address';
        }
        // URL validation
        else if (type === 'url' && value && !isValidUrl(value)) {
            isValid = false;
            errorMessage = 'Please enter a valid URL';
        }

        if (!isValid) {
            field.classList.add('error');
            showFieldError(field, errorMessage);
        }

        return isValid;
    }

    /**
     * Show field error message
     */
    function showFieldError(field, message) {
        const errorDiv = document.createElement('div');
        errorDiv.className = 'field-error';
        errorDiv.textContent = message;
        errorDiv.style.color = 'var(--color-error)';
        errorDiv.style.fontSize = '0.875rem';
        errorDiv.style.marginTop = '0.25rem';
        
        field.parentNode.appendChild(errorDiv);
    }

    /**
     * Initialize scroll animations
     */
    function initializeAnimations() {
        // Use Intersection Observer for scroll animations if supported
        if ('IntersectionObserver' in window) {
            const animationObserver = new IntersectionObserver(function(entries) {
                entries.forEach(function(entry) {
                    if (entry.isIntersecting) {
                        entry.target.classList.add('animate-in');
                    }
                });
            }, {
                threshold: 0.1,
                rootMargin: '0px 0px -50px 0px'
            });

            // Observe elements that should animate in
            const animateElements = document.querySelectorAll(
                '.game-card, .category-card, .stat-card, .news-item, .benefit-item, .advantage-item'
            );
            
            animateElements.forEach(function(element) {
                element.classList.add('animate-on-scroll');
                animationObserver.observe(element);
            });
        }
    }

    /**
     * Track page load performance
     */
    function trackPageLoad() {
        window.addEventListener('load', function() {
            // Track page load time
            if (typeof gtag !== 'undefined' && 'performance' in window) {
                const loadTime = Math.round(performance.now());
                gtag('event', 'page_load_time', {
                    'event_category': 'Performance',
                    'value': loadTime,
                    'metric_id': 'page_load'
                });
            }

            // Track user engagement
            setTimeout(function() {
                if (typeof gtag !== 'undefined') {
                    gtag('event', 'engagement_time', {
                        'event_category': 'Engagement',
                        'value': 5000,
                        'metric_id': 'time_on_page'
                    });
                }
            }, 5000);
        });
    }

    /**
     * Initialize performance monitoring
     */
    function initializePerformanceMonitoring() {
        // Monitor for layout shifts
        if ('PerformanceObserver' in window) {
            try {
                const clsObserver = new PerformanceObserver(function(entryList) {
                    for (const entry of entryList.getEntries()) {
                        if (!entry.hadRecentInput) {
                            console.log('Layout shift detected:', entry.value);
                        }
                    }
                });
                clsObserver.observe({ entryTypes: ['layout-shift'] });
            } catch (error) {
                console.warn('Performance monitoring not supported:', error);
            }
        }

        // Monitor for long tasks
        if ('PerformanceObserver' in window) {
            try {
                const longTaskObserver = new PerformanceObserver(function(entryList) {
                    for (const entry of entryList.getEntries()) {
                        console.warn('Long task detected:', entry.duration + 'ms');
                    }
                });
                longTaskObserver.observe({ entryTypes: ['longtask'] });
            } catch (error) {
                console.warn('Long task monitoring not supported:', error);
            }
        }
    }

    /**
     * Utility Functions
     */

    // Throttle function for performance
    function throttle(func, wait) {
        let timeout;
        return function executedFunction(...args) {
            const later = function() {
                clearTimeout(timeout);
                func(...args);
            };
            clearTimeout(timeout);
            timeout = setTimeout(later, wait);
        };
    }

    // Debounce function for performance
    function debounce(func, wait, immediate) {
        let timeout;
        return function executedFunction(...args) {
            const later = function() {
                timeout = null;
                if (!immediate) func(...args);
            };
            const callNow = immediate && !timeout;
            clearTimeout(timeout);
            timeout = setTimeout(later, wait);
            if (callNow) func(...args);
        };
    }

    // Email validation
    function isValidEmail(email) {
        const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
        return emailRegex.test(email);
    }

    // URL validation
    function isValidUrl(url) {
        try {
            new URL(url);
            return true;
        } catch {
            return false;
        }
    }

    // Export functions for global access if needed
    window.KontextloraMain = {
        toggleMobileMenu: toggleMobileMenu,
        closeMobileMenu: closeMobileMenu,
        smoothScrollTo: smoothScrollTo
    };

})();