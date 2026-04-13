// KinoFond — Main JS

// Navbar scroll effect
window.addEventListener('scroll', () => {
  const navbar = document.querySelector('.kf-navbar');
  if (navbar) {
    navbar.classList.toggle('scrolled', window.scrollY > 50);
  }
});

// Auto-dismiss alerts after 4s
document.querySelectorAll('.kf-alert').forEach(alert => {
  setTimeout(() => {
    const bsAlert = bootstrap.Alert.getOrCreateInstance(alert);
    bsAlert.close();
  }, 4000);
});

// AJAX Favorite toggle
document.getElementById('favBtn')?.addEventListener('click', function(e) {
  e.preventDefault();
  const btn = this;
  const url = btn.href;
  fetch(url, {
    method: 'GET',
    headers: { 'X-Requested-With': 'XMLHttpRequest' }
  })
  .then(r => r.json())
  .then(data => {
    if (data.is_favorite) {
      btn.innerHTML = '<i class="bi bi-heart-fill"></i> Sevimlilardan olib tashlash';
      btn.classList.remove('btn-outline-danger');
      btn.classList.add('btn-danger');
    } else {
      btn.innerHTML = '<i class="bi bi-heart"></i> Sevimlilarga qo\'shish';
      btn.classList.remove('btn-danger');
      btn.classList.add('btn-outline-danger');
    }
    // Show toast
    showToast(data.message);
  })
  .catch(() => window.location.href = url);
});

function showToast(msg) {
  const toast = document.createElement('div');
  toast.className = 'alert kf-alert alert-success';
  toast.style.cssText = 'position:fixed;top:80px;right:20px;z-index:9999;max-width:300px;animation:fadeIn .3s';
  toast.textContent = msg;
  document.body.appendChild(toast);
  setTimeout(() => toast.remove(), 3000);
}
