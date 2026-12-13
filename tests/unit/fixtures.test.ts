import { expect, test } from "vitest";
import { readFileSync } from "node:fs";
import { createHash } from "node:crypto";
import history from "../../data/history/places-1250.json";
import register from "../../data/history/sources.json";
import sprites from "../../public/assets/sprite-manifest.json";

test("all draft anchors match the plan and resolve their sources", () => {
  const regions = readFileSync("docs/HISTORICAL-RESEARCH.md", "utf8")
    .split("## Provinzkandidaten")[1]!.split("| Gesamt")[0]!;
  const names = regions.split("\n").filter(line => /\| \d+ \|$/.test(line))
    .flatMap(row => row.split("|")[2]!.trim().split(", "));
  expect(history.historicallyReleased).toBe(false);
  expect(history.places.map(p => p.name)).toEqual(names);
  expect(new Set(history.places.map(p => p.id)).size).toBe(49);
  const sources = register.sources.map(s => s.id);
  for (const p of history.places) {
    expect(p.reviewStatus).toBe("entwurf");
    expect(p.asOf).toBe("1250-07-01");
    expect(p.position.longitude).toBeGreaterThanOrEqual(7);
    expect(p.position.longitude).toBeLessThanOrEqual(21);
    expect(p.position.latitude).toBeGreaterThanOrEqual(45);
    expect(p.position.latitude).toBeLessThanOrEqual(52);
    for (const match of JSON.stringify(p).matchAll(/"(?:sourceId|planningSourceId)":"([^"]+)"/g))
      expect(sources).toContain(match[1]);
  }
});

test("six local illustrations match the manifest", () => {
  expect(new Set(sprites.assets.map(a => a.id)).size).toBe(6);
  for (const asset of sprites.assets) {
    expect(asset.url).toBe('./assets/' + asset.id + '.png');
    const data = readFileSync("public/" + asset.url);
    expect(createHash("sha256").update(data).digest("hex")).toBe(asset.sha256);
    expect([data.readUInt32BE(16), data.readUInt32BE(20)])
      .toEqual(asset.logicalBounds.slice(2));
  }
});
