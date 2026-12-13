"""Draw the Kronland harvest-season plates and the paired parchment proof."""
import hashlib
import json
import math
import random
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ART = Path(__file__).resolve().parent
ROOT = ART.parents[1]
ASSETS = ROOT / "public" / "assets"
sys.path.insert(0, str(ART.parent / "k004"))
from plates import canvas, etch, ground, polygon, shade

COPSE = [(60, 284), (148, 236), (268, 220), (379, 201), (581, 226),
         (640, 275), (582, 320), (400, 351), (240, 368), (93, 339)]
FIELD_EDGE = [(52, 244), (95, 183), (225, 119), (325, 117), (408, 72),
              (591, 100), (660, 154), (675, 236), (599, 283), (522, 302),
              (413, 354), (255, 362), (176, 340), (95, 316)]
INK = "#544b3b"


def oak(draw, rng, x, y, height, color):
    draw.ellipse((x - height * .21, y - 3, x + height * .45, y + 6), fill=(75, 58, 38, 95))
    crown_y = y - height * .66
    draw.line((x, y, x + 1, crown_y, x - 5, crown_y - 5),
              fill="#5b4431", width=max(2, round(height / 18)))
    draw.line((x - 2, y - 2, x - 1, crown_y + 5), fill="#a5895c", width=1)
    for dx in (-.19, .23):
        draw.line((x, crown_y + height * .4, x + height * dx, crown_y + height * .08),
                  fill="#604531", width=3)
    for index, (dx, dy, rx, ry) in enumerate(((.14, .09, .26, .22),
                                               (-.17, .05, .24, .24),
                                               (.02, -.12, .29, .26),
                                               (-.16, -.18, .19, .18))):
        cx, cy = x + dx * height, crown_y + dy * height
        wash = shade(color, ("#513f31", "#69512f", "#e7b46b", "#f0c879")[index],
                     (.44, .23, .10, .36)[index])
        points = []
        for step in range(28):
            angle = math.tau * step / 28
            burst = rng.uniform(.86, 1.15)
            points.append((cx + math.cos(angle) * rx * height * burst,
                           cy + math.sin(angle) * ry * height * burst))
        polygon(draw, points, wash, "#654833", 1)
        for _ in range(round(height * .47)):
            angle = rng.uniform(0, math.tau)
            radius = math.sqrt(rng.random()) * .81
            px = cx + math.cos(angle) * rx * height * radius
            py = cy + math.sin(angle) * ry * height * radius
            length = rng.uniform(2, height * .095)
            tone = "#fff1bd" if px < cx and py < cy else "#58412d"
            draw.arc((px, py, px + length, py + length * .64), 201, 328,
                     fill=shade(color, tone, rng.uniform(.33, .71)))


def forest():
    image, draw = canvas()
    ground(image, draw, COPSE, "#999167", 19)
    scatter = random.Random(801)
    ink = random.Random(1250)
    colors = ("#b37942", "#ad6549", "#c89a50", "#8c5741", "#a88644", "#84825a")
    trees = [(scatter.randint(104, 597), scatter.randint(157, 322), scatter.randint(42, 105))
             for _ in range(52)]
    for x, y, size in sorted(trees, key=lambda tree: tree[1]):
        oak(draw, ink, x, y, size, ink.choice(colors))
    for _ in range(105):
        x, y = ink.uniform(123, 581), ink.uniform(320, 354)
        if abs(x - 326) / 260 + abs(y - 320) / 54 > 1:
            continue
        draw.line((x, y, x + ink.uniform(2, 5), y - 1), fill=ink.choice(colors))
    for x, y, twist in ((245, 338, 1), (255, 345, -1), (269, 337, -1), (278, 347, 1),
                        (413, 330, -1), (422, 339, 1), (447, 320, 1), (454, 325, -1)):
        draw.ellipse((x, y, x + 8, y + 5), fill="#af7c44", outline="#604631")
        cap = x if twist == 1 else x + 5
        draw.ellipse((cap - 1, y - 1, cap + 3, y + 4), fill="#735739", outline="#604631")
        draw.line((cap, y, cap - twist * 3, y - 2), fill="#604631")
        draw.point((x + 4, y + 1), fill="#e2bb79")
    return image


def stubble(draw, points, seed):
    rng = random.Random(seed)
    near_left, far_left, far_right, near_right = points
    for row in range(1, 13):
        t = row / 13
        near = tuple(a + (b - a) * t for a, b in zip(near_left, near_right))
        far = tuple(a + (b - a) * t for a, b in zip(far_left, far_right))
        for column in range(1, 13):
            s = (column + rng.uniform(-.35, .35)) / 13
            x, y = (a + (b - a) * s for a, b in zip(near, far))
            draw.line((x - 4, y + 1, x + 4, y), fill="#9e7954")
            draw.line((x, y, x - 1, y - rng.uniform(2, 6)), fill="#65503a")
            draw.line((x + 1, y, x + 2, y - rng.uniform(2, 5)), fill="#e0bc79")


def haystack(draw, x, y, size, seed):
    rng = random.Random(seed)
    draw.ellipse((x - size * .72, y - 6, x + size * 1.16, y + 8), fill=(91, 67, 45, 98))
    points = [(x - size, y - 3), (x - size * .8, y - size * .40),
              (x - size * .46, y - size * .91), (x - size * .25, y - size * 1.3),
              (x + size * .04, y - size * 1.33), (x + size * .42, y - size * .90),
              (x + size * .84, y - size * .40), (x + size, y),
              (x + size * .53, y + 4), (x - size * .33, y + 4)]
    polygon(draw, points, "#b58849", "#604b32", 2)
    polygon(draw, [points[0], *points[1:5], (x - size * .06, y - size * .39),
                   (x - size * .18, y + 2)], "#d9af66", None)
    for index in range(20):
        fraction = (index - 9.5) / 10
        end = x + fraction * size
        draw.line((x - 3 + fraction * size * .12, y - size * rng.uniform(1.05, 1.26),
                   x + fraction * size * .53, y - size * .64,
                   end, y - rng.uniform(1, 6)),
                  fill=rng.choice(("#806039", "#9d7340", "#ecc782")))


def terrain():
    image, draw = canvas()
    ground(image, draw, FIELD_EDGE, "#b2a57a", 27)
    for index, (points, color, direction) in enumerate((
        ([(103, 207), (220, 147), (342, 154), (256, 221), (149, 249)], "#c1a06a", (-27, 16)),
        ([(119, 269), (246, 232), (323, 269), (228, 325), (144, 310)], "#b79663", (-24, -12)),
        ([(270, 218), (363, 161), (463, 179), (419, 237), (328, 254)], "#a07d5a", (20, 12)),
        ([(346, 273), (429, 254), (511, 271), (400, 334), (263, 344)], "#b89a67", (21, -7)),
        ([(393, 141), (445, 100), (580, 112), (609, 155), (473, 165)], "#9a9066", (-18, 9)),
        ([(468, 233), (502, 185), (612, 175), (642, 214), (576, 263)], "#bd935c", (-13, -17)),
    )):
        polygon(draw, points, color, "#88724e", 1)
        etch(image, points, color, 61 + index, 440, direction)
    stubble(draw, [(155, 232), (134, 204), (225, 155), (317, 158)], 12)
    stubble(draw, [(148, 301), (128, 270), (241, 238), (299, 268)], 70)
    stubble(draw, [(489, 231), (509, 192), (602, 182), (624, 216)], 49)
    for y, shade_color, width in ((0, "#93825d", 7), (-2, "#d2bb8a", 4)):
        draw.line([(x, base + y) for x, base in ((90, 260), (136, 257), (248, 224),
                  (334, 262), (428, 244), (480, 176), (573, 168), (640, 169))],
                  fill=shade_color, width=width, joint="curve")
    for x, y, size in ((535, 216, 15), (569, 234, 21), (210, 265, 17), (241, 284, 23),
                       (442, 295, 15), (407, 316, 20)):
        haystack(draw, x, y, size, x)
    return image


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def export(base, image):
    original = ASSETS / f"{base}.png"
    with Image.open(original) as baseline:
        width, height = baseline.size
    crop = image.crop(image.getchannel("A").getbbox())
    crop = crop.resize((width - 12, height - 12), Image.Resampling.LANCZOS)
    sprite = Image.new("RGBA", (width, height))
    sprite.paste(crop, (6, 6))
    variant = f"{base}-autumn"
    path = ASSETS / f"{variant}.png"
    sprite.save(path, optimize=True)
    return {
        "id": variant, "variantOf": base, "url": f"./assets/{path.name}",
        "source": "art/autumn/plates.py", "baseSha256": digest(original),
        "logicalBounds": [0, 0, width, height],
        "alphaBounds": list(sprite.getchannel("A").getbbox()),
        "anchorPixels": [width / 2, height / 2], "sha256": digest(path),
    }


def comparison():
    sheet = Image.new("RGB", (1100, 880), "#d8c9a6")
    draw = ImageDraw.Draw(sheet)
    title = ImageFont.load_default(size=33)
    label = ImageFont.load_default(size=19)
    draw.rectangle((15, 15, 1084, 864), outline="#99835d", width=2)
    draw.text((49, 40), "KRONLAND   /   FELD UND WALD IM HERBST", font=title, fill=INK)
    for center, season, suffix in ((295, "Grundfassung", ""), (806, "Herbst", "-autumn")):
        draw.text((center, 103), season, font=label, anchor="ms", fill=INK)
        for y, base, caption in ((268, "forest", "Wald"), (636, "terrain", "Feldflur")):
            draw.rectangle((center - 247, y - 145, center + 247, y + 209), outline="#b19c77")
            with Image.open(ASSETS / f"{base}{suffix}.png") as sprite:
                sprite.thumbnail((432, 232), Image.Resampling.LANCZOS)
                sheet.paste(sprite, (center - sprite.width // 2, y - 127), sprite)
                for x, width in ((center - 40, 64), (center + 115, 128)):
                    reduced = sprite.resize((width, round(sprite.height * width / sprite.width)),
                                            Image.Resampling.LANCZOS)
                    sheet.paste(reduced, (x - width // 2, y + 153 - reduced.height // 2), reduced)
                    draw.text((x, y + 200), f"{width} px", font=label, anchor="ms", fill=INK)
            draw.text((center - 225, y + 137), caption, font=label, fill=INK)
    sheet.save(ART / "comparison.jpg", quality=94, optimize=True)


def main():
    assets = [export(draw.__name__, draw()) for draw in (forest, terrain)]
    manifest = {
        "version": 1, "season": "autumn", "detailLevel": "regional",
        "period": "Central Europe circa 1250, generic stylistic studies",
        "light": "upper left", "anchor": "texture center",
        "provenance": "Original Kronland engravings drawn with primitives adapted from art/k004/plates.py.",
        "rights": "Project licensing pending owner decision.", "assets": assets,
    }
    (ASSETS / "autumn-manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    comparison()


if __name__ == "__main__":
    main()
