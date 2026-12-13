// ── theme.js ─────────────────────────────────────────────────
let memoryTheme = 'dark';

export function initTheme() {
  let saved = memoryTheme;
  try { saved = localStorage.getItem('sz-theme') || 'dark'; } catch {}
  applyTheme(saved);
  const btn = document.getElementById('theme-toggle');
  if (btn) {
    btn.addEventListener('click', () => {
      const current = document.documentElement.getAttribute('data-theme') || 'dark';
      applyTheme(current === 'dark' ? 'light' : 'dark');
    });
  }
}

function applyTheme(theme) {
  memoryTheme = theme;
  document.documentElement.setAttribute('data-theme', theme);
  try { localStorage.setItem('sz-theme', theme); } catch {}
  const thumb = document.querySelector('#theme-toggle .toggle-thumb');
  if (thumb) thumb.textContent = theme === 'dark' ? '🌙' : '☀️';
}
