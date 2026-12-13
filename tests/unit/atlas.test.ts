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

test("physical geography fits the same projection as the settlement anchors", async () => {
  const { default: physical } = await import("../../src/data/physical.json");
  const { project } = await import("../../src/data/atlas");
  for (const [layer, features] of Object.entries(physical)) {
    const line = layer === "rivers";
    expect(features.length).toBeGreaterThan(0);
    for (const feature of features) {
      expect(feature.length).toBeGreaterThanOrEqual(line ? 2 : 4);
      if (!line) expect(feature.at(-1)).toEqual(feature[0]);
      for (const [longitude, latitude] of feature) {
        const { x, y } = project(longitude!, latitude!);
        expect(x).toBeGreaterThanOrEqual(0);
        expect(x).toBeLessThanOrEqual(1536);
        expect(y).toBeGreaterThanOrEqual(0);
        expect(y).toBeLessThanOrEqual(1024);
      }
    }
  }
});
