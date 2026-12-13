import { expect, test } from "vitest";
import { wagonCycle, wagonPosition } from "../../src/render/animation/wagon";

test("wagon starts on the road and progresses in both directions", () => {
  const opening = wagonPosition(0);
  expect(opening.x).toBeGreaterThan(365);
  expect(wagonPosition(1).x).toBeGreaterThan(opening.x);
  const reverse = wagonPosition(0.75 * wagonCycle);
  expect(reverse.forward).toBe(false);
  expect(wagonPosition(0.75 * wagonCycle + 1).x).toBeLessThan(reverse.x);
});

test("wagon stays at the end of the road before turning and repeats without teleporting", () => {
  const swing = wagonCycle / 2 - 7;
  const before = wagonPosition(swing - 0.1);
  const after = wagonPosition(swing + 0.1);
  expect(before).toEqual({ x: 724, y: 898, forward: true });
  expect(after.forward).toBe(false);
  expect(Math.hypot(after.x - before.x, after.y - before.y)).toBeLessThan(2);
  expect(wagonPosition(wagonCycle)).toEqual(wagonPosition(0));
});
