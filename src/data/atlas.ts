import history from "../../data/history/places-1250.json";
export type Point = { x: number; y: number };
// Affine test projection with a margin for the HUD. No territorial claim.
export function project(longitude: number, latitude: number): Point {
  return { x: 110 + (longitude - 7) * 94, y: 130 + (52 - latitude) * 105 };
}
export const sites = history.places.map((place) => ({
  ...project(place.position.longitude, place.position.latitude),
  place,
}));

// Clip the world rectangle against each perpendicular bisector (Voronoi).
export function cells(points: Point[]) {
  const seen = new Set<string>();
  for (const { x, y } of points) {
    const key = x + "," + y;
    if (!(x > 0 && x < 1536 && y > 0 && y < 1024) || seen.has(key))
      throw Error("Ungültiger Ortsanker");
    seen.add(key);
  }
  return points.map((a) => {
    let polygon: Point[] = [
      { x: 0, y: 0 },
      { x: 1536, y: 0 },
      { x: 1536, y: 1024 },
      { x: 0, y: 1024 },
    ];
    for (const b of points) {
      if (a === b) continue;
      const side = (p: Point) =>
        (p.x - (a.x + b.x) / 2) * (b.x - a.x) +
        (p.y - (a.y + b.y) / 2) * (b.y - a.y);
      const next: Point[] = [];
      polygon.forEach((p, i) => {
        const q = polygon[(i + 1) % polygon.length]!;
        const d = side(p),
          e = side(q);
        if (d <= 0) next.push(p);
        if ((d < 0 && e > 0) || (e < 0 && d > 0)) {
          const t = d / (d - e);
          next.push({ x: p.x + t * (q.x - p.x), y: p.y + t * (q.y - p.y) });
        }
      });
      polygon = next;
    }
    return polygon;
  });
}
