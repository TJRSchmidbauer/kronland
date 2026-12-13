import { expect, test } from "vitest";
import { readFileSync } from "node:fs";
import { createHash } from "node:crypto";
import history from "../../data/history/places-1250.json";
import register from "../../data/history/sources.json";
import sprites from "../../public/assets/sprite-manifest.json";

test("all draft anchors match the plan and resolve their sources", () => {
  const regions = readFileSync("docs/HISTORICAL-RESEARCH.md", "utf8")
    .split("## Provinzkandidaten")[1]!
    .split("| Gesamt")[0]!;
  const names = regions
    .split("\n")
    .filter((line) => /\| \d+ \|$/.test(line))
    .flatMap((row) => row.split("|")[2]!.trim().split(", "));
  expect(history.historicallyReleased).toBe(false);
  expect(history.places.map((p) => p.name)).toEqual(names);
  expect(new Set(history.places.map((p) => p.id)).size).toBe(49);
  const sources = register.sources.map((s) => s.id);
  for (const p of history.places) {
    expect(p.reviewStatus).toBe("entwurf");
    expect(p.asOf).toBe("1250-07-01");
    expect(p.position.longitude).toBeGreaterThanOrEqual(7);
    expect(p.position.longitude).toBeLessThanOrEqual(21);
    expect(p.position.latitude).toBeGreaterThanOrEqual(45);
    expect(p.position.latitude).toBeLessThanOrEqual(52);
    for (const match of JSON.stringify(p).matchAll(
      /"(?:sourceId|planningSourceId)":"([^"]+)"/g,
    ))
      expect(sources).toContain(match[1]);
  }
});

test("six local illustrations match the manifest", () => {
  expect(new Set(sprites.assets.map((a) => a.id)).size).toBe(6);
  for (const asset of sprites.assets) {
    expect(asset.url).toBe("./assets/" + asset.id + ".png");
    const data = readFileSync("public/" + asset.url);
    expect(createHash("sha256").update(data).digest("hex")).toBe(asset.sha256);
    expect([data.readUInt32BE(16), data.readUInt32BE(20)]).toEqual(
      asset.logicalBounds.slice(2),
    );
  }
});

test("K004 plates retain provenance, PNG dimensions, center anchors and hashes", () => {
  const manifest = JSON.parse(
    readFileSync("public/assets/k004-manifest.json", "utf8"),
  );
  expect(manifest.assets).toHaveLength(5);
  for (const id of ["forest", "mountain", "terrain", "water", "keep3d"]) {
    const asset = manifest.assets.find(
      (entry: { id: string }) => entry.id === id,
    );
    expect(asset.url).toBe("./assets/" + id + ".png");
    const png = readFileSync("public/" + asset.url);
    const width = png.readUInt32BE(16);
    const height = png.readUInt32BE(20);
    expect(asset.logicalBounds).toEqual([0, 0, width, height]);
    expect(asset.anchorPixels).toEqual([width / 2, height / 2]);
    expect(createHash("sha256").update(png).digest("hex")).toBe(asset.sha256);
    expect(readFileSync(asset.source).length).toBeGreaterThan(0);
  }
});

test("dated settlement evidence resolves to an accessed source", () => {
  expect(new Set(register.sources.map((s) => s.id)).size).toBe(
    register.sources.length,
  );
  for (const place of history.places) {
    const claim = place.existence;
    const source = register.sources.find((s) => s.id === claim.sourceId);
    expect(claim.value.trim()).not.toBe("");
    expect(claim.validity.trim()).not.toBe("");
    expect(claim.locator.trim()).not.toBe("");
    expect(source?.accessedOn).toMatch(/^\d{4}-\d{2}-\d{2}$/);
    expect(source?.rights.trim()).toBeTruthy();
  }
});
