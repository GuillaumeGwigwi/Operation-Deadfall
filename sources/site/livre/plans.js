const dialog = document.querySelector('dialog');
const preview = dialog.querySelector('img');
dialog.querySelector('button').onclick = () => dialog.close();
preview.onclick = () => preview.classList.toggle('zoom');
dialog.onclick = event => { if (event.target === dialog) dialog.close(); };
for (const sheet of document.querySelectorAll('.atlas')) {
  const map = sheet.querySelector('.map');
  const buttons = sheet.querySelectorAll('.versions button');
  const save = sheet.querySelector('.save');
  let active;
  function show(index) {
    active = map.children[index];
    buttons.forEach((button, i) => {
      button.setAttribute('aria-pressed', i === index);
      map.children[i].hidden = i !== index;
    });
    save.download = active.dataset.file;
    save.href = active.src;
  }
  buttons.forEach((button, i) => button.onclick = () => show(i));
  show(0);
  map.onclick = () => {
    preview.className = '';
    preview.src = active.src;
    preview.alt = active.alt;
    dialog.showModal();
    dialog.scrollTo(0,0);
  };
  map.onkeydown = event => {
    if (['Enter',' '].includes(event.key)) {
      event.preventDefault();
      map.click();
    }
  };
}
