() => {
  const path = el => {
    if (el.id && document.querySelectorAll('#' + CSS.escape(el.id)).length === 1) return '#' + CSS.escape(el.id);
    if (!el.parentElement) return el.tagName.toLowerCase();
    const same = [...el.parentElement.children].filter(c => c.tagName === el.tagName);
    const nth = same.length > 1 ? `:nth-of-type(${same.indexOf(el) + 1})` : '';
    return path(el.parentElement) + ' > ' + el.tagName.toLowerCase() + nth;
  };
  return [...document.querySelectorAll('body *')].flatMap(el => {
    const r = el.getBoundingClientRect(), s = getComputedStyle(el);
    if (!r.width || !r.height || s.visibility === 'hidden' || s.display === 'none') return [];
    const text = el.type === 'password' ? '' : (el.value || el.innerText || '').toString().trim().slice(0, 80);
    return [{selector: path(el), text, x: r.x + scrollX, y: r.y + scrollY, w: r.width, h: r.height}];
  });
}
