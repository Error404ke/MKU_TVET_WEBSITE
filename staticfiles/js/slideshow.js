// static/js/slideshow.js
document.addEventListener('DOMContentLoaded', function() {
    const slider = document.getElementById('mainSlider');
    
    if (slider) {
        // Bootstrap carousel auto-cycles with data-bs-ride="carousel"
        // You can also add keyboard navigation
        document.addEventListener('keydown', function(e) {
            if (e.key === 'ArrowLeft') {
                // Go to previous slide
                const prevButton = slider.querySelector('.carousel-control-prev');
                if (prevButton) prevButton.click();
            } else if (e.key === 'ArrowRight') {
                // Go to next slide
                const nextButton = slider.querySelector('.carousel-control-next');
                if (nextButton) nextButton.click();
            }
        });
        
        // Pause slideshow on hover
        slider.addEventListener('mouseenter', function() {
            const carousel = bootstrap.Carousel.getInstance(this);
            if (carousel) carousel.pause();
        });
        
        slider.addEventListener('mouseleave', function() {
            const carousel = bootstrap.Carousel.getInstance(this);
            if (carousel) carousel.cycle();
        });
    }
});