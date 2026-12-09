(() => {
  'use strict';
  const announce = (message) => {
    let toast = document.getElementById('copy-toast');
    if (!toast) {
      toast = document.createElement('div');
      toast.id = 'copy-toast';
      toast.className = 'toast';
      toast.setAttribute('role', 'status');
      toast.setAttribute('aria-live', 'polite');
      document.body.appendChild(toast);
    }
    toast.textContent = message;
    toast.classList.add('show');
    clearTimeout(announce.timeout);
    announce.timeout = setTimeout(() => toast.classList.remove('show'), 2500);
  };
  const fallbackCopy = (text) => {
    const field = document.createElement('textarea');
    field.value = text;
    field.setAttribute('readonly', '');
    field.style.position = 'fixed';
    field.style.left = '-9999px';
    document.body.appendChild(field);
    field.select();
    let success = false;
    try { success = document.execCommand('copy'); } catch (_) { success = false; }
    field.remove();
    return success;
  };
  document.querySelectorAll('[data-copy]').forEach((button) => {
    button.addEventListener('click', async () => {
      const value = button.dataset.copy || '';
      let copied = false;
      if (navigator.clipboard?.writeText) {
        try { await navigator.clipboard.writeText(value); copied = true; } catch (_) { /* Fallback below. */ }
      }
      if (!copied) copied = fallbackCopy(value);
      if (copied) {
        announce('Endere\u00e7o copiado! Cole na barra de endere\u00e7os do Chrome.');
        button.textContent = 'Copiado!';
        setTimeout(() => { button.textContent = 'Copiar endere\u00e7o'; }, 2400);
      } else {
        announce('N\u00e3o foi poss\u00edvel copiar. Selecione o endere\u00e7o e use Ctrl+C.');
        const code = document.getElementById('chrome-address');
        if (code) {
          const selection = window.getSelection();
          const range = document.createRange();
          range.selectNodeContents(code);
          selection.removeAllRanges();
          selection.addRange(range);
        }
      }
    });
  });
  const search = document.querySelector('[data-demo-search]');
  const situation = document.querySelector('[data-demo-situation]');
  if (search) {
    const rows = [...document.querySelectorAll('[data-demo-row]')];
    const count = document.getElementById('sample-count');
    const normalize = (text) => text.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().trim();
    const update = () => {
      const q = normalize(search.value);
      let visible = 0;
      rows.forEach((row) => {
        const textHit = !q || normalize(row.textContent).includes(q);
        const situationHit = !situation || situation.value === 'all' || row.dataset.situation === situation.value;
        const hit = textHit && situationHit;
        row.hidden = !hit;
        if (hit) visible++;
      });
      if (count) count.textContent = `${visible} de ${rows.length} turmas de exemplo`;
    };
    search.addEventListener('input', update);
    situation?.addEventListener('change', update);
    update();
  }
})();
