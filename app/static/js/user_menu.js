document.addEventListener('DOMContentLoaded', () => {
  const btn = document.getElementById('user-menu-button');
  const menu = document.getElementById('user-menu');
  if (!btn || !menu) return;

  const toggle = () => menu.classList.toggle('hidden');
  const close = (e) => {
    if (!menu.contains(e.target) && !btn.contains(e.target)) {
      menu.classList.add('hidden');
      document.removeEventListener('click', close);
    }
  };

  btn.addEventListener('click', (e) => {
    e.stopPropagation();
    toggle();
    if (!menu.classList.contains('hidden')) {
      setTimeout(() => document.addEventListener('click', close), 0);
    }
  });
});
