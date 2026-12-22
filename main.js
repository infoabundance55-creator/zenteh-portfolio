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
function openLinkedCase() {
  const target = document.getElementById(location.hash.slice(1));
  if(target?.matches('details')) target.open = true;
}
window.addEventListener('hashchange',openLinkedCase);
openLinkedCase();
