const token = new URLSearchParams(location.search).get('token');
document.querySelectorAll('button[data-fix]').forEach(b => b.onclick = () =>
  navigator.clipboard.writeText(b.dataset.fix).then(() => b.textContent = 'Copied'));
if (location.protocol === 'http:' && token) {
  document.body.classList.add('serve');
  document.querySelectorAll('img[data-case]').forEach(img => img.onclick = e => {
    const scale = img.naturalWidth / img.clientWidth;
    const point = {testcase: img.dataset.case, x: e.offsetX * scale, y: e.offsetY * scale};
    document.querySelectorAll('.form').forEach(f => f.remove());
    const form = document.createElement('div');
    form.className = 'form';
    form.innerHTML = '<label>What is wrong at this spot?<textarea rows="3" maxlength="1000"></textarea></label><button>Save</button> <span role="status"></span>';
    img.before(form);
    form.querySelector('textarea').focus();
    form.querySelector('button').onclick = async () => {
      const comment = form.querySelector('textarea').value.trim();
      const status = form.querySelector('[role=status]');
      if (!comment) { status.textContent = 'Write the note first.'; return; }
      const res = await fetch('/notes', {method: 'POST', headers: {'Content-Type': 'application/json', 'X-Token': token},
        body: JSON.stringify({...point, comment})});
      status.textContent = res.ok ? 'Saved. Type in chat: check my notes' : 'Could not save.';
    };
  });
}
