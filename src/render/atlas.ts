import {
  Container,
  Graphics,
  Sprite,
  Text,
  Assets,
  type Texture,
} from "pixi.js";
import { sites, cells, project } from "../data/atlas";

export async function atlas() {
  const layer = new Container();
  const paper = layer.addChild(
    new Graphics().rect(0, 0, 1536, 1024).fill(0xd8c9a6),
  );
  // Fine, deterministic engraving marks; decorative and independent of territory.
  for (let i = 0; i < 1800; i++) {
    const x = (i * 107.33) % 1536,
      y = (i * 721.719) % 1024;
    paper.moveTo(x, y).lineTo(x + 5 + 6 * Math.cos(y * 0.11), y - 2);
  }
  paper.stroke({ width: 1, alpha: 0.14, color: 0x544b3b });
  // Generalised hand-drawn corridors for orientation only.
  for (const river of [
    [
      [8.2, 47.95],
      [9.95, 48.4],
      [11.4, 48.75],
      [12.1, 49],
      [13.45, 48.57],
      [14.3, 48.3],
      [15.6, 48.41],
      [16.37, 48.2],
      [17.1, 48.14],
      [18.95, 47.8],
      [19.05, 47.5],
      [18.9, 45],
    ],
    [
      [9.5, 47.5],
      [8.6, 47.65],
      [7.6, 47.56],
      [7.8, 48.6],
      [8.45, 49.5],
      [8.3, 50],
      [7.6, 50.4],
      [7, 51],
    ],
    [
      [11.4, 47.27],
      [12.1, 47.6],
      [12.13, 47.86],
      [13.45, 48.57],
    ],
    [
      [14.5, 48.65],
      [14.42, 50.08],
      [14.47, 50.35],
      [13.74, 51.05],
      [12.7, 51.85],
    ],
  ]) {
    river.forEach(([lon, lat], i) => {
      const p = project(lon!, lat!);
      if (i === 0) paper.moveTo(p.x, p.y);
      else paper.lineTo(p.x, p.y);
    });
    paper.stroke({ color: 0x78979c, width: 5, cap: "round", join: "round" });
  }
  const textures = await Promise.all(
    ["forest", "mountain", "small", "terrain", "medium", "large"].map((file) =>
      Assets.load<Texture>("./assets/" + file + ".png"),
    ),
  );
  for (let i = 0; i < 95; i++) {
    const alpine = i < 25;
    const x = alpine ? 155 + i * 34 : 90 + ((i * 193) % 1360);
    const y = alpine ? 658 + Math.sin(i * 0.35) * 28 : 100 + ((i * 317) % 789);
    if (sites.some((s) => Math.hypot(s.x - x, s.y - y) < 48)) continue;
    const s = layer.addChild(
      new Sprite(textures[alpine ? 1 : i % 3 === 0 ? 3 : 0]),
    );
    s.position.set(x, y);
    s.anchor.set(0.5);
    s.scale.set((alpine ? 88 : 52) / s.width);
    s.alpha = 0.79;
  }
  const politics = layer.addChild(new Graphics());
  const polygons = cells(sites);
  polygons.forEach((ring, i) => {
    politics
      .poly(ring.flatMap((p) => [p.x, p.y]))
      .fill({
        color: [0x783e36, 0x495f73, 0x788060, 0xc0a16b][i % 4]!,
        alpha: 0.23,
      })
      .stroke({ width: 1, color: 0x544b3b, alpha: 0.6 });
  });
  politics.visible = false;
  const marker = layer.addChild(new Graphics());
  let selected = -1;
  const symbols = sites.map(({ x, y, place }) => {
    const capital = ["wien", "prag", "regensburg", "mailand"].includes(
      place.id,
    );
    const hub = [
      "nuernberg",
      "buda",
      "venedig",
      "breslau",
      "krakau",
      "augsburg",
    ].includes(place.id);
    const icon = layer.addChild(
      new Sprite(textures[capital ? 5 : hub ? 4 : 2]),
    );
    icon.anchor.set(0.5);
    icon.position.set(x, y);
    icon.scale.set((capital ? 57 : hub ? 44 : 33) / icon.width);
    const label = layer.addChild(
      new Text({
        text: place.name,
        resolution: 2,
        style: {
          fontFamily: "Georgia, serif",
          fontSize: 18,
          fontWeight: "bold",
          fill: 0x33281d,
          stroke: { color: 0xf2e5bf, width: 4 },
        },
      }),
    );
    label.anchor.set(0.5, 0);
    return { icon, label };
  });
  function layout() {
    const z = layer.scale.x;
    const boxes: { x: number; y: number; w: number }[] = [];
    const order = symbols.map((_, i) => i);
    if (selected >= 0) order.unshift(...order.splice(selected, 1));
    for (const i of order) {
      const { icon, label } = symbols[i]!;
      const x = icon.x * z + layer.x,
        y = icon.y * z + layer.y;
      icon.visible =
        x > -60 && x < innerWidth + 60 && y > -50 && y < innerHeight + 50;
      label.visible = false;
      if (!icon.visible) continue;
      label.scale.set(Math.min(1.3, 1 / z));
      label.position.set(icon.x, icon.y + icon.height * 0.48);
      const w = (label.width * z) / 2;
      const cy = y + icon.height * 0.48 * z;
      if (
        i !== selected &&
        ((z < 1.1 && i % 3 !== 0) ||
          boxes.some(
            (b) => Math.abs(x - b.x) < b.w + w + 6 && Math.abs(cy - b.y) < 24,
          ))
      )
        continue;
      label.visible = true;
      boxes.push({ x, y: cy, w });
    }
  }
  function select(index: number) {
    selected = index;
    marker.clear();
    const site = sites[index];
    if (site)
      marker
        .circle(site.x, site.y, 23)
        .fill({ color: 0xffefb5, alpha: 0.65 })
        .stroke({ width: 3, color: 0x783e36 });
    layout();
    return site?.place;
  }
  function hit(x: number, y: number) {
    let best = -1,
      dist = Math.max(22 / layer.scale.x, 18);
    sites.forEach((s, i) => {
      const d = Math.hypot(s.x - x, s.y - y);
      if (d < dist) {
        best = i;
        dist = d;
      }
    });
    return best;
  }
  return { layer, politics, select, layout, hit };
}
