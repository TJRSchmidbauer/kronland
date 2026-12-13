import { expect, test } from "vitest";
import { corridorPoint, corridors } from "../../src/data/corridors";
import { sites } from "../../src/data/atlas";

test("corridors have unique identifiers, citations, and visible limits", () => {
  expect(corridors.length).toBeGreaterThanOrEqual(3);
  expect(new Set(corridors.map(({ id }) => id)).size).toBe(corridors.length);
  for (const {
    url,
    kind,
    period,
    points,
    claim,
    locator,
    limit,
  } of corridors) {
    expect(new URL(url).protocol).toBe("https:");
    expect(["land", "wasser"]).toContain(kind);
    expect([period, claim, locator, limit].every((value) => value.trim())).toBe(
      true,
    );
    expect(points.length).toBeGreaterThanOrEqual(2);
    for (const [index, { x, y }] of points.entries()) {
      expect(x).toBeGreaterThanOrEqual(0);
      expect(x).toBeLessThanOrEqual(1536);
      expect(y).toBeGreaterThanOrEqual(0);
      expect(y).toBeLessThanOrEqual(1024);
      expect({ x, y }).not.toEqual(points[index - 1]);
    }
  }
});

test("corridor endpoints reuse the independently located settlement anchors", () => {
  const town = sites.find(({ place }) => place.id === "regensburg")!;
  expect(corridorPoint("regensburg")).toEqual({ x: town.x, y: town.y });
  expect(() => corridorPoint("missing")).toThrow("Unbekannter Verkehrsknoten");
});
