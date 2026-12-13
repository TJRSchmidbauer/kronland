import type { Point } from "../../data/atlas";

// World pixels traced from the illustrated road south of the Danube.
const waypoints: Point[] = [
  { x: 365, y: 692 },
  { x: 397, y: 701 },
  { x: 425, y: 713 },
  { x: 456, y: 722 },
  { x: 476, y: 737 },
  { x: 499, y: 754 },
  { x: 522, y: 765 },
  { x: 534, y: 784 },
  { x: 541, y: 803 },
  { x: 556, y: 815 },
  { x: 594, y: 828 },
  { x: 626, y: 844 },
  { x: 657, y: 859 },
  { x: 684, y: 877 },
  { x: 724, y: 898 },
];

const segments = waypoints.slice(1).map((end, i) => {
  const start = waypoints[i]!;
  return { start, end, length: Math.hypot(end.x - start.x, end.y - start.y) };
});
const routeLength = segments.reduce(
  (total, segment) => total + segment.length,
  0,
);
const speed = 13;
const stop = 1.2;
const travel = routeLength / speed;
export const wagonCycle = 2 * (travel + stop);

export function wagonPosition(seconds: number) {
  // Start the preview on the open track rather than beside the town.
  const phase = (((seconds + 7) % wagonCycle) + wagonCycle) % wagonCycle;
  const forward = phase <= travel + stop;
  const distance = forward
    ? phase * speed
    : routeLength - (phase - travel - stop) * speed;
  let remainder = Math.max(0, Math.min(routeLength, distance));
  for (const { start, end, length } of segments) {
    if (remainder <= length) {
      const t = remainder / length;
      return {
        x: start.x + t * (end.x - start.x),
        y: start.y + t * (end.y - start.y),
        forward,
      };
    }
    remainder -= length;
  }
  return { ...waypoints.at(-1)!, forward };
}
