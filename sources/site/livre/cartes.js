const viewer = document.querySelector('dialog');
const scrollArea = document.getElementById('map-scroll');
const plate = scrollArea.querySelector('img');
function resizeMap(scale) {
  plate.style.width = Math.round(scrollArea.clientWidth * scale) + 'px';
}
for (const button of document.querySelectorAll('button.map')) {
  button.onclick = () => {
    const source = button.querySelector('img');
    plate.src = source.src;
    plate.alt = source.alt;
    viewer.showModal();
    resizeMap(Math.max(1, source.naturalWidth / scrollArea.clientWidth));
    scrollArea.scrollTo(0, 0);
  };
}
viewer.querySelector('[data-fit]').onclick = () => resizeMap(1);
viewer.querySelector('[data-detail]').onclick = () => resizeMap(Math.max(1, plate.naturalWidth / scrollArea.clientWidth));
viewer.querySelector('[data-close]').onclick = () => viewer.close();
