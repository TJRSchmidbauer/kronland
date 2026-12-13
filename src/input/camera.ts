const worldWidth = 1536;
const worldHeight = 1024;
const storageKey = 'kronland.camera.v1';
const tapSlop = 6;

type Point = { x: number; y: number };

function clamp(value: number, min: number, max: number) {
  return Math.min(max, Math.max(min, value));
}

function midpoint(a: Point, b: Point): Point {
  return { x: (a.x + b.x) / 2, y: (a.y + b.y) / 2 };
}

function distance(a: Point, b: Point) {
  return Math.hypot(a.x - b.x, a.y - b.y);
}

export function camera(
  canvas: HTMLCanvasElement,
  change: (x: number, y: number, scale: number) => void,
  tap: (worldX: number, worldY: number) => void,
) {
  let width = 0;
  let height = 0;
  let minScale = 1;
  let scale = 1;
  let x = 0;
  let y = 0;
  let initialCenter: Point = { x: worldWidth / 2, y: worldHeight / 2 };
  let initialZoom = 1;
  const pointers = new Map<number, Point>();
  let origin: Point | undefined;

  try {
    const saved = JSON.parse(window.localStorage.getItem(storageKey) ?? 'null');
    if (saved && Number.isFinite(saved.x) && Number.isFinite(saved.y) && Number.isFinite(saved.zoom)) {
      initialCenter = { x: saved.x, y: saved.y };
      initialZoom = clamp(saved.zoom, 1, 3);
    }
  } catch {
    // Camera input remains available when storage is disabled.
  }

  function worldPoint(point: Point): Point {
    return { x: (point.x - x) / scale, y: (point.y - y) / scale };
  }

  function publish() {
    x = clamp(x, Math.min(0, width - worldWidth * scale), 0);
    y = clamp(y, Math.min(0, height - worldHeight * scale), 0);
    change(x, y, scale);
  }

  function persist() {
    const focus = worldPoint({ x: width / 2, y: height / 2 });
    try {
      window.localStorage.setItem(storageKey, JSON.stringify({ ...focus, zoom: scale / minScale }));
    } catch {
      // Storage availability does not affect camera input.
    }
  }

  function cancel() {
    const ids = [...pointers.keys()];
    pointers.clear();
    origin = undefined;
    for (const id of ids) {
      if (canvas.hasPointerCapture(id)) canvas.releasePointerCapture(id);
    }
  }

  function resize() {
    const rect = canvas.getBoundingClientRect();
    const nextWidth = rect.width || window.innerWidth;
    const nextHeight = rect.height || window.innerHeight;
    if (nextWidth === width && nextHeight === height) return;
    const focus = width ? worldPoint({ x: width / 2, y: height / 2 }) : initialCenter;
    const zoom = width ? scale / minScale : initialZoom;
    cancel();
    width = nextWidth;
    height = nextHeight;
    minScale = Math.max(width / worldWidth, height / worldHeight);
    scale = minScale * zoom;
    x = width / 2 - focus.x * scale;
    y = height / 2 - focus.y * scale;
    publish();
  }

  function transform(from: Point, to: Point, factor: number) {
    const focus = worldPoint(from);
    scale = clamp(scale * factor, minScale, minScale * 3);
    x = to.x - focus.x * scale;
    y = to.y - focus.y * scale;
    publish();
  }

  function localPoint(event: MouseEvent): Point {
    const rect = canvas.getBoundingClientRect();
    return { x: event.clientX - rect.left, y: event.clientY - rect.top };
  }

  canvas.style.touchAction = 'none';
  canvas.addEventListener('pointerdown', event => {
    if (event.button !== 0 || pointers.has(event.pointerId)) return;
    const point = localPoint(event);
    origin = pointers.size === 0 ? point : undefined;
    pointers.set(event.pointerId, point);
    canvas.setPointerCapture(event.pointerId);
  });

  function move(event: PointerEvent) {
    const previous = pointers.get(event.pointerId);
    if (!previous) return;
    const before = [...pointers.values()];
    const point = localPoint(event);
    pointers.set(event.pointerId, point);
    if (before.length === 1) {
      if (origin && distance(origin, point) < tapSlop) return;
      const start = origin ?? previous;
      origin = undefined;
      x += point.x - start.x;
      y += point.y - start.y;
      publish();
    } else {
      const after = [...pointers.values()];
      const startDistance = distance(before[0]!, before[1]!);
      const endDistance = distance(after[0]!, after[1]!);
      if (startDistance > 0 && endDistance > 0) {
        transform(midpoint(before[0]!, before[1]!), midpoint(after[0]!, after[1]!), endDistance / startDistance);
      }
    }
  }

  canvas.addEventListener('pointermove', move);
  canvas.addEventListener('pointerup', event => {
    if (!pointers.has(event.pointerId)) return;
    move(event);
    if (origin) {
      const point = worldPoint(localPoint(event));
      tap(point.x, point.y);
    }
    origin = undefined;
    pointers.delete(event.pointerId);
    persist();
  });

  function interrupt() {
    if (pointers.size) persist();
    cancel();
  }

  function cancelPointer(event: PointerEvent) {
    if (pointers.has(event.pointerId)) interrupt();
  }

  canvas.addEventListener('pointercancel', cancelPointer);
  canvas.addEventListener('lostpointercapture', cancelPointer);
  canvas.addEventListener('wheel', event => {
    event.preventDefault();
    const point = localPoint(event);
    const delta = event.deltaY * (event.deltaMode === 1 ? 16 : event.deltaMode === 2 ? height : 1);
    transform(point, point, Math.exp(-delta / 500));
    persist();
  }, { passive: false });
  window.addEventListener('blur', interrupt);
  document.addEventListener('visibilitychange', () => {
    if (document.hidden) interrupt();
  });
  window.addEventListener('resize', resize);
  if (typeof ResizeObserver !== 'undefined') new ResizeObserver(resize).observe(canvas);
  resize();

  return {
    zoom(factor: number) {
      if (!Number.isFinite(factor) || factor <= 0) return;
      const focus = { x: width / 2, y: height / 2 };
      transform(focus, focus, factor);
      persist();
    },
    center(worldX: number, worldY: number) {
      if (!Number.isFinite(worldX) || !Number.isFinite(worldY)) return;
      x = width / 2 - worldX * scale;
      y = height / 2 - worldY * scale;
      publish();
      persist();
    },
  };
}
