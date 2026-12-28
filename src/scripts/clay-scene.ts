// Plays short pre-rendered movements on top of a still 3D picture.
// Each sheet holds numbered pictures of one part of the scene; 0 stands for the still picture itself.
type Sheet = { x: number; y: number; w: number; h: number; cols: number };
type Act = { order: number[]; fps: number; still: number };

const span = (a: number, b: number) => Array.from({ length: Math.abs(b - a) + 1 }, (_, i) => a + (b > a ? i : -i));
const wave = [...span(1, 5), ...span(6, 13), ...span(6, 13), ...span(5, 1)];

// order: which pictures are shown one after another; still: the one shown when motion is reduced
const ACTS: Record<string, Record<string, Act>> = {
  friends: {
    wheel: { order: wave, fps: 16, still: 5 },
    signer: { order: [...span(1, 18), 18, 18, 18, ...span(19, 21)], fps: 12, still: 8 },
    cane: { order: wave, fps: 16, still: 5 },
    child: { order: wave, fps: 16, still: 5 },
    dog: { order: [...span(1, 8), ...span(1, 8), ...span(1, 8)], fps: 18, still: 2 },
    elder: { order: [...span(1, 8), 8, 8, 8, 8, 8, 8, ...span(7, 1)], fps: 14, still: 8 },
    cat: { order: [...span(1, 6), 6, 6, 6, 7, 8, ...Array(8).fill(9), 8, 7, 6, 6, 6, 6, ...span(5, 1)], fps: 12, still: 6 },
    rabbit: { order: [...span(1, 9), 0, 0, ...span(1, 9)], fps: 18, still: 4 },
    bird: { order: [...span(1, 8), ...span(1, 8)], fps: 16, still: 3 },
  },
  talk: {
    history: { order: [...span(1, 16)], fps: 9, still: 9 },
    game: { order: [...span(1, 16)], fps: 10, still: 8 },
    shop: { order: [...span(1, 16)], fps: 9, still: 9 },
  },
  paths: {
    left: { order: span(1, 28), fps: 10, still: 20 },
    right: { order: span(1, 28), fps: 10, still: 20 },
  },
};

document.querySelectorAll<HTMLElement>('[data-scene]').forEach((root) => {
  const scene = root.dataset.scene!;
  const acts = ACTS[scene];
  const sheets: Record<string, Sheet> = JSON.parse(root.dataset.sheets!);
  const picture = root.querySelector('img')!;
  const canvas = root.querySelector('canvas')!;
  const ctx = canvas.getContext('2d')!;
  const say = root.querySelector('.scene-say')!;
  const still = window.matchMedia('(prefers-reduced-motion: reduce)');
  const images = new Map<string, Promise<HTMLImageElement>>();
  const playing = new Map<string, { image: HTMLImageElement; start: number; shown: number }>();
  let rest: HTMLCanvasElement | undefined;
  let frame = 0;

  const load = (name: string) => {
    if (!images.has(name)) {
      const img = new Image();
      img.src = `/assets/${scene}/${name}.webp`;
      const ready = img.decode().then(() => img);
      ready.catch(() => images.delete(name));
      images.set(name, ready);
    }
    return images.get(name)!;
  };

  // Some browsers measure a crop of an <img> on the page in its displayed size, not its own size.
  // So the picture is copied whole, once, and every later crop is taken from that copy.
  const copyPicture = () => {
    rest = document.createElement('canvas');
    rest.width = canvas.width;
    rest.height = canvas.height;
    rest.getContext('2d')!.drawImage(picture, 0, 0, rest.width, rest.height);
  };
  const paint = (act: string, image: HTMLImageElement, n: number) => {
    const { x, y, w, h, cols } = sheets[act];
    // the outermost pixels bleed into the next picture of the sheet, so leave them out
    const e = 2, iw = w - e * 2, ih = h - e * 2;
    const from = n === 0 ? rest! : image;
    const sx = n === 0 ? x : ((n - 1) % cols) * w;
    const sy = n === 0 ? y : Math.floor((n - 1) / cols) * h;
    ctx.clearRect(x + e, y + e, iw, ih);
    ctx.drawImage(from, sx + e, sy + e, iw, ih, x + e, y + e, iw, ih);
  };
  const overlap = (a: Sheet, b: Sheet) => a.x < b.x + b.w && b.x < a.x + a.w && a.y < b.y + b.h && b.y < a.y + a.h;
  const tick = (time: number) => {
    frame = 0;
    playing.forEach((p, act) => {
      const { order, fps } = acts[act];
      const i = Math.max(0, Math.floor(((time - p.start) / 1000) * fps));
      const n = i < order.length ? order[i] : 0;
      if (n !== p.shown) paint(act, p.image, n);
      p.shown = n;
      if (i >= order.length) playing.delete(act);
    });
    if (playing.size) frame = requestAnimationFrame(tick);
  };

  root.querySelectorAll('button').forEach((button) => {
    const act = button.dataset.act!;
    const warm = () => { load(act).catch(() => {}); };
    button.addEventListener('pointerenter', warm);
    button.addEventListener('focus', warm);
    button.addEventListener('click', async () => {
      say.textContent = button.dataset.say!;
      let image: HTMLImageElement;
      try { [image] = await Promise.all([load(act), picture.decode()]); } catch { return; }
      if (playing.has(act)) return;
      if (!rest) copyPicture();
      if (!root.classList.contains('is-live')) {
        ctx.drawImage(rest!, 0, 0);
        root.classList.add('is-live');
      }
      if (still.matches) {
        ctx.clearRect(0, 0, canvas.width, canvas.height);
        ctx.drawImage(rest!, 0, 0);
        paint(act, image, acts[act].still);
        return;
      }
      // movements that share a piece of the picture take turns: the earlier one goes back first
      playing.forEach((p, other) => {
        if (overlap(sheets[act], sheets[other])) { paint(other, p.image, 0); playing.delete(other); }
      });
      playing.set(act, { image, start: performance.now(), shown: -1 });
      if (!frame) frame = requestAnimationFrame(tick);
    });
  });
});
