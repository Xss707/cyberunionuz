// Auth functionality
document.addEventListener('DOMContentLoaded', function() {
    console.log('Auth JS loaded');
    
    // Get modal elements
    const authModal = document.getElementById('authModal');
    const authForm = document.getElementById('authForm');
    const modalTitle = document.getElementById('modalTitle');
    const switchMode = document.getElementById('switchMode');
    const switchText = document.getElementById('switchText');
    const nameField = document.getElementById('nameField');
    const confirmPasswordField = document.getElementById('confirmPasswordField');
    const closeModal = document.getElementById('closeModal');
    
    let isLoginMode = true;
    
    // Switch between login/register
    if (switchMode) {
        switchMode.addEventListener('click', function(e) {
            e.preventDefault();
            isLoginMode = !isLoginMode;
            updateAuthFormMode();
        });
    }
    
    // Close modal
    if (closeModal) {
        closeModal.addEventListener('click', function() {
            if (authModal) authModal.classList.remove('active');
        });
    }
    
    // Close modal when clicking outside
    window.addEventListener('click', function(e) {
        if (authModal && e.target === authModal) {
            authModal.classList.remove('active');
        }
    });
    
    function updateAuthFormMode() {
        if (!modalTitle || !switchText || !switchMode) return;
        
        if (isLoginMode) {
            modalTitle.textContent = 'Kirish';
            switchText.textContent = 'Hisobingiz yo\'qmi?';
            switchMode.textContent = 'Ro\'yxatdan o\'tish';
            if (nameField) nameField.style.display = 'none';
            if (confirmPasswordField) confirmPasswordField.style.display = 'none';
        } else {
            modalTitle.textContent = 'Ro\'yxatdan o\'tish';
            switchText.textContent = 'Hisobingiz bormi?';
            switchMode.textContent = 'Kirish';
            if (nameField) nameField.style.display = 'block';
            if (confirmPasswordField) confirmPasswordField.style.display = 'block';
        }
    }
    
    // Initialize
    updateAuthFormMode();
});