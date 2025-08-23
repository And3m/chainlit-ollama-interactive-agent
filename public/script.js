/**
 * AI Chat Assistant - Theme Management
 */

// Theme toggle functionality
function initTheme() {
    // Load saved theme or default to dark
    const savedTheme = localStorage.getItem('chat-theme') || 'dark';
    document.documentElement.setAttribute('data-theme', savedTheme);
}

function toggleTheme() {
    const current = document.documentElement.getAttribute('data-theme') || 'dark';
    const newTheme = current === 'light' ? 'dark' : 'light';
    
    document.documentElement.setAttribute('data-theme', newTheme);
    localStorage.setItem('chat-theme', newTheme);
}

// Initialize on load
document.addEventListener('DOMContentLoaded', initTheme);
