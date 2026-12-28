document.addEventListener('DOMContentLoaded', function () {
  const toggleBtn = document.querySelector('[data-nav-toggle]');
  const navPanel = document.querySelector('[data-nav-panel]');

  if (toggleBtn && navPanel) {
    toggleBtn.addEventListener('click', function () {
      const isOpen = navPanel.classList.toggle('is-open');
      toggleBtn.setAttribute('aria-expanded', isOpen ? 'true' : 'false');
    });

    document.addEventListener('keydown', function (event) {
      if (event.key === 'Escape' && navPanel.classList.contains('is-open')) {
        navPanel.classList.remove('is-open');
        toggleBtn.setAttribute('aria-expanded', 'false');
        toggleBtn.focus();
      }
    });
  }

  document.querySelectorAll('[data-dismiss-alert]').forEach(function (button) {
    button.addEventListener('click', function () {
      const alertBox = button.closest('.alert');
      if (alertBox) {
        alertBox.remove();
      }
    });
  });
});
