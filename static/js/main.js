// Añadir a favoritos desde cualquier página
document.addEventListener('click', async (e) => {
    const btn = e.target.closest('[data-favorite]');
    if (!btn) return;
    const { type, id, name, logo } = btn.dataset;
    const res = await fetch('/favorites/add', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ type, id: parseInt(id), name, logo })
    });
    if (res.ok) {
        btn.textContent = '★ Guardado';
        btn.disabled = true;
    }
});

// Resaltar fila de equipo en tabla según hover
document.querySelectorAll('.standings-table tbody tr').forEach(row => {
    row.style.cursor = 'pointer';
    row.addEventListener('click', () => {
        const link = row.querySelector('a');
        if (link) window.location = link.href;
    });
});
