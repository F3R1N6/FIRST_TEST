// ---------- NAV MOBILE TOGGLE ----------
document.addEventListener('DOMContentLoaded', function () {
  const toggle = document.querySelector('.nav-toggle');
  const menu = document.querySelector('.nav ul');
  if (toggle && menu) {
    toggle.addEventListener('click', function () {
      menu.classList.toggle('open');
    });
  }

  // ---------- RADIO CARD VISUAL STATE (urgencia) ----------
  document.querySelectorAll('.radio-card').forEach(function (card) {
    const input = card.querySelector('input');
    if (!input) return;
    function sync() {
      document.querySelectorAll('.radio-card').forEach(function (c) {
        if (c.querySelector('input').name === input.name) c.classList.remove('checked');
      });
      if (input.checked) card.classList.add('checked');
    }
    input.addEventListener('change', sync);
    sync();
  });

  // ---------- COTIZADOR: actualizar tarjeta de servicio al cambiar selección ----------
  const servicioSelect = document.getElementById('servicio-select');
  if (servicioSelect) {
    servicioSelect.addEventListener('change', function () {
      // Submit del formulario "mini" para refrescar detalles del servicio elegido (vía GET)
      const url = new URL(window.location.href.split('?')[0]);
      url.searchParams.set('servicio', servicioSelect.value);
      window.location.href = url.toString();
    });
  }

  // ---------- Smooth-scroll a anclas internas ----------
  document.querySelectorAll('a[href^="#"]').forEach(function (a) {
    a.addEventListener('click', function (e) {
      const id = a.getAttribute('href');
      if (id.length > 1) {
        const target = document.querySelector(id);
        if (target) {
          e.preventDefault();
          target.scrollIntoView({ behavior: 'smooth', block: 'start' });
        }
      }
    });
  });
});
