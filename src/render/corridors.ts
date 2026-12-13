import { Container, Graphics } from "pixi.js";
import { corridors } from "../data/corridors";
import type { Point } from "../data/atlas";

function dashes(graphic: Graphics, points: Point[], dash: number, gap: number) {
  let phase = 0;
  const period = dash + gap;
  for (let i = 1; i < points.length; i++) {
    const start = points[i - 1]!;
    const end = points[i]!;
    const dx = end.x - start.x;
    const dy = end.y - start.y;
    const length = Math.hypot(dx, dy);
    for (let distance = 0; distance < length; ) {
      const drawing = phase < dash;
      const left = (drawing ? dash : period) - phase;
      const step = Math.min(left, length - distance);
      const next = distance + step;
      if (drawing)
        graphic
          .moveTo(
            start.x + (dx * distance) / length,
            start.y + (dy * distance) / length,
          )
          .lineTo(
            start.x + (dx * next) / length,
            start.y + (dy * next) / length,
          );
      phase = step === left ? (drawing ? dash : 0) : phase + step;
      distance = next;
    }
  }
}

export function corridorLayer() {
  const layer = new Container();
  layer.visible = false;
  const lines = corridors.map(({ id, kind, points }) => {
    const graphic = new Graphics();
    dashes(graphic, points, 9, 10);
    graphic.stroke({ width: 7, color: 0xf6e4b7, cap: "round" });
    dashes(graphic, points, 9, 10);
    graphic.stroke({
      width: 3.8,
      color: kind === "wasser" ? 0x214659 : 0x783e36,
      cap: "round",
    });
    layer.addChild(graphic);
    return { id, graphic };
  });
  return {
    layer,
    emphasize(id: string) {
      for (const line of lines)
        line.graphic.alpha = !id || line.id === id ? 1 : 0.26;
    },
  };
}
