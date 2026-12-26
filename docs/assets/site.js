const menu = document.querySelector('#menu');
function toggleMenu(open) {
  menu.setAttribute('aria-expanded', open);
  document.querySelector('header').classList.toggle('open',open);
}
menu.onclick = () => toggleMenu(menu.getAttribute('aria-expanded') !== 'true');
document.querySelector('#nav').onclick = () => toggleMenu(false);
document.querySelector('header').addEventListener('focusout', e => {
  if (!e.currentTarget.contains(e.relatedTarget)) toggleMenu(false);
});
document.addEventListener('keydown', e => {
  if (e.key === 'Escape' && menu.getAttribute('aria-expanded')==='true') {
    toggleMenu(false);
    menu.focus();
  }
});
const hero = document.querySelector('.hero');
if (hero) {
  const slides = [...hero.querySelectorAll('.slide')];
  const place = hero.querySelector('#place');
  let active = 0;
  function change(step) {
    slides[active].hidden = true;
    active = (active + step + slides.length) % slides.length;
    const slide = slides[active];
    slide.hidden = false;
    place.querySelector('span').textContent = slide.dataset.place;
    place.href = slide.dataset.path;
    hero.querySelector('#number').textContent = String(active + 1).padStart(2,'0');
    hero.querySelector('.track div').style.width = (active+1)/slides.length * 100+'%';
  }
  hero.querySelectorAll('button').forEach((b,i) => b.onclick = () => change(i ? 1 : -1));
  hero.onkeydown = e => {
    if (e.key==='ArrowRight') change(1);
    if (e.key==='ArrowLeft') change(-1);
  };
  let start;
  hero.addEventListener('touchstart', e => start=e.touches[0],{passive:true});
  hero.addEventListener('touchend', e => {
    const end=e.changedTouches[0];
    const dx=end.clientX-start.clientX;
    if (Math.abs(dx)>55 && Math.abs(dx)>2*Math.abs(end.clientY-start.clientY)) change(dx<0?1:-1);
  });
}
const filters = document.querySelectorAll('.filters button');
filters.forEach((b,i) => b.onclick = () => {
  filters.forEach(x => x.setAttribute('aria-pressed',x===b));
  document.querySelectorAll('[data-category]').forEach(x=> x.hidden=!!i && x.dataset.category!==b.textContent);
});
const form = document.querySelector('form');
if (form) {
  const [person,email,choice,message,trap] = form.elements;
  const result = document.querySelector('#result');
  const service = new URLSearchParams(location.search).get('palvelu');
  if (service && [...choice.options].some(o=>o.value===service)) choice.value=service;
  form.oninput = () => {
    message.setCustomValidity('');
    result.hidden=true;
    result.querySelector('p').textContent='';
  };
  form.onsubmit = e => {
    e.preventDefault();
    if (trap.value) return;
    if (!message.value.trim()) {
      message.setCustomValidity('Kirjoita viesti.');
      message.reportValidity();
      return;
    }
    result.querySelector('p').textContent=[person.value,email.value,choice.selectedOptions[0].text,'',message.value.trim()].join('\n');
    result.hidden=false;
    result.focus();
  };
}
