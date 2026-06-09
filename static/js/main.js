// Auto-hide Django flash messages after 4 seconds with fade out
(function () {
  function hideMessages() {
    const els = document.querySelectorAll('.django-messages, .messages, .alert, .msg');
    els.forEach((el) => {
      setTimeout(() => {
        el.style.transition = 'opacity 0.4s ease';
        el.style.opacity = '0';
        setTimeout(() => {
          el.style.display = 'none';
        }, 450);
      }, 4000);
    });
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', hideMessages);
  } else {
    hideMessages();
  }
})();

