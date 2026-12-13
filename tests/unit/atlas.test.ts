import { test, expect } from "vitest";
import { cells, sites } from "../../src/data/atlas";
for (const points of [
  sites,
  Array.from({ length: 350 }, (_, i) => ({
    x: 30 + (i % 25) * 60,
    y: 30 + Math.floor(i / 25) * 72,
  })),
]) {
  test(
    points.length + " convex cells cover the sheet and contain their anchors",
    () => {
      let area = 0;
      const polygons = cells(points);
      expect(polygons).toHaveLength(points.length);
      polygons.forEach((ring, i) => {
        const center = points[i]!;
        expect(ring.length).toBeGreaterThanOrEqual(3);
        ring.forEach((a, j) => {
          const b = ring[(j + 1) % ring.length]!;
          const cross =
            (a.x - center.x) * (b.y - center.y) -
            (b.x - center.x) * (a.y - center.y);
          expect(cross).toBeGreaterThanOrEqual(-1e-7);
          area += cross / 2;
        });
      });
      expect(area).toBeCloseTo(1536 * 1024, 5);
    },
  );
}
test("rejects duplicate and nonfinite positions", () => {
  expect(() => cells([sites[0]!, sites[0]!])).toThrow();
  expect(() => cells([{ x: 1, y: NaN }])).toThrow();
});
