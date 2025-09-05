// Main JavaScript functionality
document.addEventListener('DOMContentLoaded', function() {
    console.log('Main JS loaded');
    
    // Smooth scrolling for anchor links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function(e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });
    
    // Handle buy buttons
    document.querySelectorAll('.buy-btn').forEach(button => {
        button.addEventListener('click', function() {
            console.log('Buy button clicked');
            const courseTitle = this.getAttribute('data-course');
            
            // Show contact modal
            showContactModal(courseTitle);
        });
    });
    
    // Close contact modal
    const closeContactModal = document.getElementById('closeContactModal');
    if (closeContactModal) {
        closeContactModal.addEventListener('click', function() {
            const contactModal = document.getElementById('contactModal');
            if (contactModal) {
                contactModal.classList.remove('active');
            }
        });
    }
    
    // Close modals when clicking outside
    window.addEventListener('click', function(e) {
        const contactModal = document.getElementById('contactModal');
        if (contactModal && e.target === contactModal) {
            contactModal.classList.remove('active');
        }
    });
    
    // Auto-hide messages after 5 seconds
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(alert => {
        setTimeout(() => {
            alert.style.opacity = '0';
            setTimeout(() => alert.remove(), 300);
        }, 5000);
    });
    
    // Set current year in footer
    const yearElement = document.getElementById('year');
    if (yearElement) {
        yearElement.textContent = new Date().getFullYear();
    }
    
    function showContactModal(courseTitle) {
        const contactModal = document.getElementById('contactModal');
        const selectedCourse = document.getElementById('selectedCourse');
        
        if (selectedCourse) {
            selectedCourse.textContent = courseTitle;
        }
        if (contactModal) {
            contactModal.classList.add('active');
        }
    }
});