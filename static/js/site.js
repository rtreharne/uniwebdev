window.setTimeout(() => document.querySelectorAll('.messages').forEach((el) => el.remove()), 6000);


document.querySelectorAll('.carousel').forEach((track) => {
  // Show the cards in a different order on every page load (Fisher-Yates shuffle).
  const cards = Array.from(track.children);
  for (let i = cards.length - 1; i > 0; i -= 1) {
    const j = Math.floor(Math.random() * (i + 1));
    [cards[i], cards[j]] = [cards[j], cards[i]];
  }
  track.append(...cards);
  track.scrollLeft = 0;

  const controls = track.previousElementSibling;
  const [prev, next] = controls.querySelectorAll('button[data-dir]');
  const toggle = controls.querySelector('.rotate-toggle');
  const update = () => {
    const max = track.scrollWidth - track.clientWidth;
    controls.hidden = max <= 1;
    prev.disabled = track.scrollLeft <= 1;
    next.disabled = track.scrollLeft >= max - 1;
  };
  controls.addEventListener('click', (event) => {
    const button = event.target.closest('button[data-dir]');
    if (!button) return;
    touched = Date.now();
    move(Number(button.dataset.dir));
  });

  // Slow rotation: one card every few seconds, then back to the start.
  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  let playing = !reducedMotion;
  let touched = 0;
  const move = (direction) => {
    const card = track.firstElementChild;
    const step = card.offsetWidth + parseFloat(getComputedStyle(track).columnGap);
    track.scrollBy({ left: step * direction, behavior: 'smooth' });
  };
  const showToggle = () => {
    toggle.textContent = playing ? '❚❚' : '▶';
    toggle.setAttribute('aria-label', playing ? 'Pause rotation' : 'Start rotation');
  };
  toggle.addEventListener('click', () => { playing = !playing; touched = 0; showToggle(); });
  ['touchstart', 'touchend', 'wheel'].forEach((type) =>
    track.addEventListener(type, () => { touched = Date.now(); }, { passive: true }));
  window.setInterval(() => {
    const busy = track.matches(':hover, :focus-within') || Date.now() - touched < 8000;
    const box = track.getBoundingClientRect();
    const onScreen = box.top < window.innerHeight && box.bottom > 0;
    if (!playing || busy || !onScreen || document.hidden || controls.hidden) return;
    if (next.disabled) track.scrollTo({ left: 0, behavior: 'smooth' });
    else move(1);
  }, 5000);
  showToggle();
  track.addEventListener('scroll', update, { passive: true });
  window.addEventListener('resize', update);
  update();
});
