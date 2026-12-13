import {
  Container,
  Graphics,
  Sprite,
  Text,
  Assets,
  type Texture,
} from "pixi.js";
import { sites, cells } from "../data/atlas";
import { corridorLayer } from "./corridors";

export async function atlas() {
  const layer = new Container();
  const [summer, fall] = await Promise.all([
    Assets.load<Texture>("./terrain/atlas-summer.webp"),
    Assets.load<Texture>("./terrain/atlas-autumn.webp"),
  ]);
  const plate = layer.addChild(new Sprite(summer));
  plate.width = 1536;
  plate.height = 1024;
  const textures = await Promise.all(
    ["small", "medium", "large"].map((name) =>
      Assets.load<Texture>("./assets/" + name + ".png"),
    ),
  );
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
  const routes = corridorLayer();
  layer.addChild(routes.layer);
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
      new Sprite(textures[capital ? 2 : hub ? 1 : 0]),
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
    return {
      icon,
      label,
      priority: capital ? 2 : hub ? 1 : 0,
      width: label.width,
    };
  });
  const ranked = symbols
    .map((_, i) => i)
    .sort((a, b) => symbols[b]!.priority - symbols[a]!.priority);
  function layout() {
    const z = layer.scale.x;
    const boxes: { x: number; y: number; w: number }[] = [];
    const order = [...ranked];
    if (selected >= 0)
      order.unshift(...order.splice(order.indexOf(selected), 1));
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
      const w = (symbols[i]!.width * label.scale.x * z) / 2;
      const cy = y + icon.height * 0.48 * z;
      if (
        i !== selected &&
        ((z < 1.1 && symbols[i]!.priority === 0 && i % 3 !== 0) ||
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
  return {
    layer,
    politics,
    routes,
    select,
    layout,
    hit,
    autumn(active: boolean) {
      plate.texture = active ? fall : summer;
    },
  };
}
