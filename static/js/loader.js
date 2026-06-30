// ===== Loading Animation JavaScript =====
document.addEventListener('DOMContentLoaded', function() {
    const loader = document.getElementById('loaderOverlay');
    
    // Hide loader after page is fully loaded
    function hideLoader() {
        if (loader) {
            loader.classList.add('hidden');
            // Remove loader from DOM after animation completes
            setTimeout(function() {
                loader.style.display = 'none';
            }, 800);
        }
    }
    
    // Show loader initially
    if (loader) {
        loader.classList.remove('hidden');
        loader.style.display = 'flex';
    }
    
    // Hide loader when page is fully loaded - Changed to 3 seconds
    if (document.readyState === 'complete') {
        setTimeout(hideLoader, 3000);  // Changed from 5000 to 3000
    } else {
        window.addEventListener('load', function() {
            setTimeout(hideLoader, 3000);  // Changed from 5000 to 3000
        });
    }
    
    // Fallback: Hide loader after 5 seconds even if page doesn't load fully
    setTimeout(hideLoader, 5000);  // Changed from 8000 to 5000
});

// Handle page navigation (for Turbolinks/HTMX or SPA)
document.addEventListener('turbo:load', function() {
    // Re-initialize loader for Turbo/HTMX navigation
    // This ensures loader shows on page transitions
});

// Handle AJAX navigation (if using HTMX)
document.addEventListener('htmx:beforeRequest', function() {
    // Show loader before HTMX request
    const loader = document.getElementById('loaderOverlay');
    if (loader) {
        loader.classList.remove('hidden');
        loader.style.display = 'flex';
    }
});

document.addEventListener('htmx:afterRequest', function() {
    // Hide loader after HTMX request
    const loader = document.getElementById('loaderOverlay');
    if (loader) {
        setTimeout(function() {
            loader.classList.add('hidden');
            setTimeout(function() {
                loader.style.display = 'none';
            }, 800);
        }, 500);
    }
});
