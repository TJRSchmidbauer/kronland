import { afterEach, describe, expect, it, vi } from 'vitest';
import { camera } from '../../src/input/camera';

function fixture() {
  const values = new Map<string, string>();
  const window = Object.assign(new EventTarget(), {
    localStorage: {
      getItem: (key: string) => values.get(key) ?? null,
      setItem: (key: string, value: string) => values.set(key, value),
    },
  });
  const canvas = Object.assign(new EventTarget(), {
    style: {},
    setPointerCapture: vi.fn(),
    releasePointerCapture: vi.fn(),
    hasPointerCapture: () => true,
    getBoundingClientRect: () => rect,
  });
  const rect = { width: 768, height: 512, left: 10, top: 20 };
  vi.stubGlobal('window', window);
  vi.stubGlobal('document', Object.assign(new EventTarget(), { hidden: false }));
  const change = vi.fn<(x: number, y: number, scale: number) => void>();
  const tap = vi.fn<(x: number, y: number) => void>();
  const start = () => camera(canvas as unknown as HTMLCanvasElement, change, tap);
  function pointer(type: string, pointerId: number, x: number, y: number) {
    canvas.dispatchEvent(Object.assign(new Event(type), {
      pointerId, button: 0, clientX: x + rect.left, clientY: y + rect.top,
    }));
  }
  return { start, change, tap, pointer, window, rect };
}

afterEach(() => vi.unstubAllGlobals());

describe('camera', () => {
  it('covers the viewport, clamps zoom and pan, and restores the camera', () => {
    const { start, change, window, rect } = fixture();
    const controls = start();
    expect(change).toHaveBeenLastCalledWith(0, 0, 0.5);
    controls.zoom(10);
    expect(change).toHaveBeenLastCalledWith(-768, -512, 1.5);
    controls.center(0, 0);
    expect(change).toHaveBeenLastCalledWith(0, 0, 1.5);
    start();
    expect(change).toHaveBeenLastCalledWith(0, 0, 1.5);
    rect.width = 1536;
    window.dispatchEvent(new Event('resize'));
    expect(change.mock.lastCall?.[2]).toBe(3);
  });

  it('maps taps to world coordinates and suppresses taps after dragging', () => {
    const { start, change, tap, pointer } = fixture();
    start().zoom(2);
    pointer('pointerdown', 1, 384, 256);
    pointer('pointerup', 1, 384, 256);
    expect(tap).toHaveBeenCalledWith(768, 512);
    pointer('pointerdown', 2, 384, 256);
    pointer('pointermove', 2, 424, 286);
    pointer('pointerup', 2, 424, 286);
    expect(change).toHaveBeenLastCalledWith(-344, -226, 1);
    expect(tap).toHaveBeenCalledTimes(1);
  });

  it('anchors pinch zoom and cancels selection on pinch completion or blur', () => {
    const { start, change, tap, pointer, window } = fixture();
    start();
    pointer('pointerdown', 1, 284, 256);
    pointer('pointerdown', 2, 484, 256);
    pointer('pointermove', 2, 584, 256);
    expect(change).toHaveBeenLastCalledWith(-142, -128, 0.75);
    pointer('pointerup', 2, 584, 256);
    pointer('pointerup', 1, 284, 256);
    pointer('pointerdown', 3, 384, 256);
    window.dispatchEvent(new Event('blur'));
    pointer('pointerup', 3, 384, 256);
    expect(tap).not.toHaveBeenCalled();
  });
});
