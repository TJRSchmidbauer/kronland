import {
  Assets,
  Container,
  Graphics,
  Sprite,
  Text,
  type Texture,
} from "pixi.js";
import { wagonPosition } from "./animation/wagon";
import history from "../../data/history/places-1250.json";

// Illustration coordinates only, independent of geographic anchors.
const towns = [
  { id: "kelheim", x: 309, y: 626, width: 135, image: "small" },
  { id: "regensburg", x: 763, y: 690, width: 221, image: "large" },
  { id: "straubing", x: 1150, y: 685, width: 169, image: "medium" },
];
export async function world() {
  const layer = new Container();
  async function sprite(file: string, x: number, y: number, width: number) {
    const s = new Sprite(await Assets.load<Texture>("./" + file));
    s.anchor.set(0.5);
    s.position.set(x, y);
    s.scale.set(width / s.width);
    return s;
  }
  layer.addChild(await sprite("terrain/donau.webp", 768, 512, 1536));
  const politics = layer.addChild(new Graphics());
  politics
    .poly([0, 0, 490, 0, 560, 252, 472, 480, 621, 730, 530, 1024, 0, 1024])
    .fill({ color: 0x91342c, alpha: 0.31 });
  politics
    .poly([
      1536, 0, 1080, 0, 985, 297, 1050, 514, 910, 830, 960, 1024, 1536, 1024,
    ])
    .fill({ color: 0x354e81, alpha: 0.34 });
  politics.visible = false;
  layer.addChild(
    await sprite("assets/castle.png", 1100, 288, 110),
    await sprite("assets/village.png", 708, 337, 90),
  );
  const army = layer.addChild(await sprite("assets/army.png", 475, 303, 101));
  const glow = layer.addChild(new Graphics());
  for (const town of towns) {
    const { x, y, width, image, id } = town;
    const place = history.places.find((p) => p.id === id)!;
    layer.addChild(await sprite("assets/" + image + ".png", x, y, width));
    const label = new Text({
      text: place.name,
      resolution: 2,
      style: {
        fontFamily: "Georgia, serif",
        fontSize: id === "regensburg" ? 32 : 26,
        fontWeight: "bold",
        fill: 0x312618,
        stroke: { color: 0xf9ecc7, width: 5, join: "round" },
      },
    });
    label.anchor.set(0.5);
    label.position.set(x, y + width * 0.34 + 14);
    layer.addChild(label);
  }
  const wagon = layer.addChild(await sprite("assets/wagon.png", 0, 0, 84));
  wagon.anchor.set(0.5, 0.8);
  const wagonScale = wagon.scale.x;
  const water = layer.addChild(new Graphics());
  for (const [x, y] of [
    [359, 530],
    [530, 466],
    [903, 570],
    [1150, 508],
    [1375, 579],
  ] as const)
    for (let i = 0; i < 5; i++)
      water.ellipse(x + i * 7, y + i * 4, 9, 1).fill(0xfff9d8);
  const smoke = layer.addChild(new Graphics());
  for (let i = 0; i < 6; i++)
    smoke
      .circle(763 + i * 2, 654 - i * 6, 4 + i)
      .fill({ color: 0xeee7d7, alpha: 0.28 });
  const lights = layer.addChild(new Graphics());
  lights.visible = false;
  for (const town of towns) {
    for (let i = 0; i < 9; i++) {
      const x = town.x + (i - 4) * town.width * 0.062;
      const y = town.y + Math.cos(i * 2.7) * town.width * 0.055;
      lights.circle(x, y, 5).fill({ color: 0xffae38, alpha: 0.35 });
      lights.rect(x - 1, y - 2, 2, 4).fill(0xfff8b3);
    }
  }
  return {
    lights,
    layer,
    politics,
    positionOf: (id: string) => towns.find((town) => town.id === id)!,
    select(x: number, y: number) {
      glow.clear();
      const t = towns.find(
        (t) =>
          Math.abs(x - t.x) < t.width * 0.56 &&
          y > t.y - t.width * 0.43 &&
          y < t.y + t.width * 0.34 + 36,
      );
      if (t)
        glow
          .ellipse(t.x, t.y + t.width * 0.14, t.width * 0.56, t.width * 0.24)
          .fill({ color: 0xffe399, alpha: 0.6 })
          .stroke({ width: 4, color: 0x783e36 });
      return history.places.find((p) => p.id === t?.id);
    },
    animate(seconds: number, reduced: boolean) {
      smoke.visible = water.visible = wagon.visible = !reduced;
      if (wagon.visible) {
        const { x, y, forward } = wagonPosition(seconds);
        wagon.position.set(x, y);
        wagon.scale.x = forward ? wagonScale : -wagonScale;
      }
      army.x = 464 + 96 * Math.sin(seconds * 0.18);
      army.y =
        301 +
        17 * Math.sin(seconds * 0.18) +
        (reduced ? 0 : Math.sin(seconds * 8) * 1.5);
      water.x = 10 * Math.sin(seconds);
      water.alpha = 0.46 + 0.27 * Math.sin(seconds * 2);
      smoke.y = (-seconds * 9) % 30;
      smoke.alpha = Math.sin((-smoke.y * Math.PI) / 30);
    },
  };
}
