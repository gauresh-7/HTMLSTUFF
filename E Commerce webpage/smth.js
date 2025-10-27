function toggleTheme() {
    document.body.classList.toggle('darkmode');
    document.body.classList.toggle('lightmode');

    const toggleBtn = document.querySelector('.theme-toggle');
    toggleBtn.textContent = document.body.classList.contains('dark-mode') ? 'Switch to Light Mode' : 'Switch to Dark Mode';

}