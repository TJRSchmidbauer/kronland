"""Generate K004 transparent engravings and three side-by-side comparison plates."""
import hashlib
import json
import random
import sys
from pathlib import Path

from PIL import Image, ImageColor, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "art" / "k004"
ASSETS = ROOT / "public" / "assets"
INK = "#544b3b"


def canvas():
    image = Image.new("RGBA", (720, 440))
    return image, ImageDraw.Draw(image)


def polygon(draw, points, color, outline=INK, width=2):
    draw.polygon(points, fill=color)
    if outline:
        draw.line([*points, points[0]], fill=outline, width=width, joint="curve")


def shade(color, toward, amount):
    return tuple(round(a + (b - a) * amount)
                 for a, b in zip(ImageColor.getrgb(color), ImageColor.getrgb(toward)))


def etch(image, points, color, seed, count, direction=(-11, 6), tone=INK):
    """Clip irregular ink strokes to a single watercolor facet."""
    clip = Image.new("L", image.size)
    ImageDraw.Draw(clip).polygon(points, fill=255)
    facet = Image.new("RGBA", image.size)
    draw = ImageDraw.Draw(facet)
    rng = random.Random(seed)
    xs, ys = zip(*points)
    for _ in range(count):
        x, y = rng.uniform(min(xs), max(xs)), rng.uniform(min(ys), max(ys))
        n = rng.uniform(.35, 1.65)
        draw.line((x, y, x + direction[0] * n, y + direction[1] * n),
                  fill=shade(color, tone, rng.uniform(.14, .56)), width=rng.choice((1, 1, 2)))
    image.paste(facet, (0, 0), Image.composite(facet.getchannel("A"), Image.new("L", image.size), clip))


def ground(image, draw, points, color, seed):
    for radius, opacity in ((19, 28), (10, 36)):
        draw.polygon([(x + radius, y + radius // 3) for x, y in points], fill=(80, 66, 43, opacity))
    polygon(draw, points, color, None)
    etch(image, points, color, seed, 320, (-14, 4))
    rng = random.Random(seed)
    for a, b in zip(points, points[1:] + points[:1]):
        for _ in range(10):
            t = rng.random()
            x, y = (u + (v - u) * t for u, v in zip(a, b))
            draw.line((x, y, x + rng.uniform(-12, 12), y + rng.uniform(-5, 6)),
                      fill=shade(color, INK, .28), width=1)


def forest():
    image, draw = canvas()
    ground(image, draw, [(60, 284), (148, 236), (268, 220), (379, 201), (581, 226),
                        (640, 275), (582, 320), (400, 351), (240, 368), (93, 339)], "#94976a", 19)
    rng = random.Random(801)
    trees = [(rng.randint(104, 597), rng.randint(157, 322), rng.randint(42, 105))
             for _ in range(70)]
    for x, y, size in sorted(trees, key=lambda tree: tree[1]):
        draw.ellipse((x - size * .29, y - 4, x + size * .44, y + 5), fill=(63, 61, 43, 82))
        draw.line((x, y, x - 1, y - size * .6), fill="#614d36", width=4)
        for tier, color in ((0, "#5a634a"), (1, "#697653"), (2, "#788060")):
            tip = y - size * (.64 + tier * .18)
            spread = size * (.30 - .054 * tier)
            foot = tip + size * .46
            points = [(x, tip), (x + spread * .52, foot - 12), (x + spread, foot),
                      (x + spread * .39, foot - 2), (x + 2, foot + 5),
                      (x - spread * .26, foot), (x - spread, foot + 2),
                      (x - spread * .51, foot - 10)]
            polygon(draw, points, color, "#4e5941", 1)
            draw.line((x, tip + 4, x - spread * .57, foot - 3), fill="#a2a475", width=1)
            for i in range(3):
                off = (i + 1) * spread * .18
                draw.line((x + off / 2, tip + 12 + i * 5, x + off * 1.8, foot - 1),
                          fill="#424c38", width=1)
    return image


def mountain():
    image, draw = canvas()
    ground(image, draw, [(41, 295), (145, 211), (350, 214), (490, 198), (655, 270),
                        (669, 334), (538, 371), (328, 383), (155, 366), (59, 337)], "#a9a078", 77)
    for index, (x, y, height, width) in enumerate(((450, 253, 183, 142), (262, 273, 191, 157),
                                                    (373, 308, 262, 197), (167, 312, 169, 120),
                                                    (533, 312, 170, 124), (307, 341, 136, 129))):
        peak = (x, y - height)
        ridge = [(x + width * .09, y - height * .71), (x + width * .05, y - height * .50),
                 (x + width * .23, y - height * .28), (x + width * .18, y + 14)]
        left = [peak, (x - width * .31, y - height * .58), (x - width * .61, y - height * .37),
                (x - width, y + 1), (x - width * .46, y - 9), ridge[-1], *reversed(ridge[:-1])]
        right = [peak, (x + width * .29, y - height * .70), (x + width * .61, y - height * .43),
                 (x + width * .69, y - height * .32), (x + width, y + 2), *reversed(ridge)]
        for facet, color, direction in ((left, "#bfb19b", (-13, 19)),
                                         (right, "#948778", (13, 17))):
            polygon(draw, facet, color)
            etch(image, facet, color, 12 + index, 480, direction)
        draw.line((peak, *ridge), fill="#655c4f", width=2)
        for offset in (.16, .32, .55, .74):
            draw.line((x + width * offset * .43, y - height * (.83 - offset * .63),
                       x + width * offset * .82, y - height * (.53 - offset * .45),
                       x + width * (offset + .08), y - 12), fill="#746657", width=2)
        if height > 180:
            polygon(draw, [peak, (x + width * .29, y - height * .70),
                            (x + width * .14, y - height * .74),
                            (x + width * .09, y - height * .70),
                            (x - width * .01, y - height * .83),
                            (x - width * .16, y - height * .77)], "#d8d1b9", None)
    return image


def water():
    image, draw = canvas()
    points = [(75, 182), (133, 139), (204, 148), (306, 179), (359, 169), (403, 112),
              (489, 93), (592, 119), (654, 150), (637, 191), (560, 204), (462, 178),
              (427, 212), (393, 268), (320, 291), (235, 260), (160, 258), (96, 296),
              (47, 265), (54, 222)]
    banks = [(347 + (x - 347) * 1.045, 198 + (y - 198) * 1.16) for x, y in points]
    ground(image, draw, banks, "#a99c73", 58)
    polygon(draw, points, "#78979c", "#687d77")
    etch(image, points, "#78979c", 47, 840, (30, -1), "#edf0d4")
    etch(image, points, "#78979c", 18, 320, (21, -2), "#32565b")
    for chain in (points[:10], points[11:]):
        draw.line([(x, y + 4) for x, y in chain], fill="#b9c9b2", width=2, joint="curve")
    return image


def terrain():
    image, draw = canvas()
    ground(image, draw, [(52, 244), (95, 183), (225, 119), (325, 117), (408, 72),
                        (591, 100), (660, 154), (675, 236), (599, 283), (522, 302),
                        (413, 354), (255, 362), (176, 340), (95, 316)], "#b9ae83", 27)
    for seed, (points, color, direction) in enumerate((
        ([(103, 207), (220, 147), (342, 154), (256, 221), (149, 249)], "#b39b64", (-27, 16)),
        ([(119, 269), (246, 232), (323, 269), (228, 325), (144, 310)], "#b8a277", (-24, -12)),
        ([(270, 218), (363, 161), (463, 179), (419, 237), (328, 254)], "#a28c5c", (20, 12)),
        ([(346, 273), (429, 254), (511, 271), (400, 334), (263, 344)], "#b7a16e", (21, -7)),
        ([(393, 141), (445, 100), (580, 112), (609, 155), (473, 165)], "#a1a176", (-18, 9)),
        ([(468, 233), (502, 185), (612, 175), (642, 214), (576, 263)], "#beab72", (-13, -17)),
    )):
        polygon(draw, points, color, "#93815b", 1)
        etch(image, points, color, 6 + seed, 650, direction)
    draw.line([(90, 260), (136, 257), (248, 224), (334, 262), (428, 244),
               (480, 176), (573, 168), (640, 169)], fill="#93825d", width=7, joint="curve")
    draw.line([(90, 258), (136, 255), (248, 222), (334, 260), (428, 242),
               (480, 174), (573, 166), (640, 167)], fill="#d2bb8a", width=4, joint="curve")
    return image


def save_sprite(name, image, width, source):
    cropped = image.crop(image.getchannel("A").getbbox())
    cropped = cropped.resize((width - 12, round(cropped.height * (width - 12) / cropped.width)),
                             Image.Resampling.LANCZOS)
    sprite = Image.new("RGBA", (width, cropped.height + 12))
    sprite.paste(cropped, (6, 6))
    path = ASSETS / f"{name}.png"
    sprite.save(path, optimize=True)
    return {
        "id": name, "url": f"./assets/{path.name}", "source": source,
        "logicalBounds": [0, 0, *sprite.size], "alphaBounds": list(sprite.getchannel("A").getbbox()),
        "anchorPixels": [sprite.width / 2, sprite.height / 2], "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
    }


def comparisons():
    columns = ("castle", "keep3d", "forest", "mountain", "water", "terrain")
    labels = ("Burg · Illustration", "Burg · 3D-Render", "Wald", "Gebirge", "Fluss", "Feldflur")
    for scale, width in (("overview", 64), ("regional", 128), ("detail", 240)):
        panel = Image.new("RGB", (1056, 668), "#d8c9a6")
        draw = ImageDraw.Draw(panel)
        draw.rectangle((18, 18, 1037, 649), outline="#9b815b", width=2)
        title = ImageFont.load_default(size=31)
        label = ImageFont.load_default(size=17)
        draw.text((50, 42), f"KRONLAND   /   {scale.upper()}", font=title, fill="#493b2c")
        draw.text((50, 83), f"K004   ·   Spritebreite {width} px   ·   Zentraler Anker",
                  font=label, fill="#665744")
        for index, (name, caption) in enumerate(zip(columns, labels)):
            x, y = 201 + index % 3 * 327, 234 + index // 3 * 250
            draw.rectangle((x - 150, y - 100, x + 150, y + 113), outline="#b9a784")
            with Image.open(ASSETS / f"{name}.png") as sprite:
                sprite = sprite.resize((width, round(sprite.height * width / sprite.width)),
                                       Image.Resampling.LANCZOS)
                panel.paste(sprite, (x - sprite.width // 2, y - sprite.height // 2), sprite)
            draw.text((x, y + 104), caption, anchor="ms", font=label, fill="#493b2c")
        panel.save(ART / f"comparison-{scale}.jpg", quality=94, optimize=True)


def main():
    assets = [save_sprite(draw.__name__, draw(), 480, "art/k004/plates.py")
              for draw in (forest, mountain, water, terrain)]
    with Image.open(sys.argv[1]) as keep:
        assets.append(save_sprite("keep3d", keep.convert("RGBA"), 420, "art/k004/keep.py"))
    manifest = {
        "version": 1, "period": "Central Europe circa 1250, generic stylistic studies",
        "detailLevel": "regional", "light": "upper left", "anchor": "texture center",
        "provenance": "Original Kronland artwork with no imported art or models.",
        "rights": "Project licensing pending owner decision.", "assets": assets,
    }
    (ASSETS / "k004-manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    comparisons()


if __name__ == "__main__":
    main()
