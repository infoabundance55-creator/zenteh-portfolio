const menu = document.getElementById('menu');
const links = document.getElementById('links');
function toggleMenu(open) {
  links.classList.toggle('open',open);
  menu.setAttribute('aria-expanded',String(open));
}
menu.onclick = () => toggleMenu(!links.classList.contains('open'));
document.addEventListener('click',e => { if(!menu.contains(e.target)) toggleMenu(false); });
const modal = document.querySelector('dialog');
const photo = document.getElementById('photo');
let index = 0, gallery = [];
function showPhoto(n) {
  index = (n + gallery.length) % gallery.length;
  const img = gallery[index];
  photo.src = img.src;
  photo.alt = img.alt;
  document.querySelector('#caption').textContent = img.alt;
  document.querySelector('#counter').textContent = (index + 1) + ' / ' + gallery.length;
  for (const id of ['prev','next']) document.getElementById(id).hidden = gallery.length < 2;
}
document.querySelectorAll('.gallery').forEach(group => {
  group.querySelectorAll('button').forEach((btn,n) => {
    btn.onclick = () => {
      gallery = [...group.querySelectorAll('img')];
      showPhoto(n);
      modal.showModal();
    };
  });
});
document.querySelector('#close').onclick = () => modal.close();
document.querySelector('#prev').onclick = () => showPhoto(index-1);
document.querySelector('#next').onclick = () => showPhoto(index+1);
modal.onclick = e => { if(e.target === modal) modal.close(); };
document.addEventListener('keydown', e => {
  if(modal.open) {
    if(e.key === 'ArrowLeft') showPhoto(index-1);
    if(e.key === 'ArrowRight') showPhoto(index+1);
  } else if(e.key === 'Escape' && links.classList.contains('open')) {
    toggleMenu(false);
    menu.focus();
  }
});

// Both websites are visible together. Only the device framing changes.
const devicePicker = document.querySelector('.switch');
const screens = document.querySelectorAll('.screen');
devicePicker.hidden = false;
devicePicker.querySelectorAll('button').forEach(button => {
  button.onclick = () => {
    const mobile = button.dataset.device === 'mobile';
    devicePicker.querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed',String(b === button)));
    screens.forEach(screen => {
      const [desktopImg, mobileImg] = screen.querySelectorAll('img');
      desktopImg.hidden = mobile;
      mobileImg.hidden = !mobile;
    });
  };
});
screens.forEach(screen => {
  screen.onclick = () => {
    gallery = [...screen.querySelectorAll('img')];
    showPhoto(gallery.findIndex(img => !img.hidden));
    modal.showModal();
  };
});
let start = null;
photo.addEventListener('touchstart', event => {
  start = event.touches.length === 1 ? event.touches[0] : null;
}, {passive:true});
photo.addEventListener('touchend', event => {
  if(!start || !event.changedTouches.length) return;
  const end = event.changedTouches[0];
  const dx = end.clientX - start.clientX;
  if(Math.abs(dx) > 48 && Math.abs(dx) > Math.abs(end.clientY - start.clientY)*1.6){
    showPhoto(index + (dx < 0 ? 1 : -1));
  }
  start = null;
});

const filters = document.querySelector('.filters');
const cases = [...document.querySelectorAll('.case')];
const zh = document.documentElement.lang.startsWith('zh');
function filterWork(key) {
  filters.querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed',String(b.dataset.filter === key)));
  let count = 0;
  for (const item of cases) {
    item.hidden = key !== 'all' && !item.dataset.groups.split(' ').includes(key);
    if(!item.hidden) count++;
  }
  filters.querySelector('.count').textContent = zh ? count+' 个案例' : count + (count===1?' case':' cases');
  updateProgress();
}
filters.hidden = false;
filters.querySelectorAll('button').forEach(b => b.onclick = () => filterWork(b.dataset.filter));
const progress = document.querySelector('.reading');
const back = document.querySelector('#to-top');
function updateProgress(){
  const range = document.documentElement.scrollHeight - innerHeight;
  progress.style.transform = 'scaleX(' + (range>0 ? Math.min(1,Math.max(0,scrollY/range)) : 0) + ')';
  back.hidden = scrollY < innerHeight;
}
window.addEventListener('scroll',updateProgress,{passive:true});
window.addEventListener('resize',updateProgress);
window.addEventListener('load',updateProgress);
window.addEventListener('hashchange',() => {
  const requested = document.getElementById(location.hash.slice(1));
  if (requested?.matches('.case[hidden]')) {
    filterWork('all');
    requested.scrollIntoView();
  }
});
filterWork('all');

// Preserve the section in view when switching languages on the hosted site.
const languageLink = document.querySelector('.lang');
if (!languageLink.getAttribute('href').startsWith('#')) {
  languageLink.addEventListener('click', () => {
    const sections = document.querySelectorAll('main section[id], .case:not([hidden]), #contact');
    const active = [...sections].findLast(el => el.getBoundingClientRect().top < innerHeight * .35);
    languageLink.hash = active?.id || '';
  });
}
