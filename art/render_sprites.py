"""Render original Kronland sprites with Pillow, using an orthographic plan."""
from pathlib import Path
import hashlib
import json
import math
import random

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "public" / "assets"
INK = "#43372b"
STONE = ("#d5bf92", "#a68a65")
ROOF = ("#a66547", "#733f31")
GREENS = ("#899261", "#65764e", "#aaa66e")


def mix(a, b, amount):
    values = [tuple(bytes.fromhex(c.removeprefix("#"))) for c in (a, b)]
    return tuple(round(x + (y - x) * amount) for x, y in zip(*values))


class Engraving:
    def __init__(self, seed):
        self.rng = random.Random(seed)
        self.image = Image.new("RGBA", (1440, 1200))
        self.draw = ImageDraw.Draw(self.image, "RGBA")

    def point(self, x, y, z=0):
        return 680 + (x - y) * 2.0, 430 + (x + y) * .88 - z * 2.08

    def polygon(self, points, fill, border=INK, width=2):
        pts = [self.point(*p) for p in points]
        self.draw.polygon(pts, fill)
        if border:
            self.draw.line(pts + pts[:1], border, width, joint="curve")

    def line(self, points, color=INK, width=2):
        self.draw.line([self.point(*p) for p in points], color, width, joint="curve")

    def ground(self, w, d, cultivated=False):
        # A low apron with irregular edges lets each stamp settle into any terrain.
        vertices = [
            (-9, 0), (0, -8), (w * .27, -10), (w * .62, -7), (w + 5, -4),
            (w + 12, d * .28), (w + 13, d * .74), (w + 8, d + 6),
            (w * .71, d + 11), (w * .39, d + 13), (w * .18, d + 10),
            (-6, d + 6), (-10, d * .62), (-12, d * .2),
        ]
        for off, tone in ((9, (74, 62, 42, 34)), (6, (86, 67, 45, 54)), (3, "#817952")):
            self.polygon([(x + off, y - off * .15, -1) for x, y in vertices], tone, None)
        self.polygon([(x, y, 0) for x, y in vertices], "#b0a776", "#746747")
        for _ in range(round(w * d * .08)):
            x = self.rng.uniform(-7, w + 7)
            y = self.rng.uniform(-4, d + 7)
            length = self.rng.uniform(.8, 3.2)
            self.line([(x, y, .2), (x + length, y - length * .35, .2)],
                      self.rng.choice(("#847952", "#93875f", "#c5b98b")), 1)
        if cultivated:
            self.polygon([(34, 24, .3), (57, 23, .3), (57, 47, .3), (34, 47, .3)], "#b9a170", "#877650")
            for x in range(35, 57, 2):
                self.line([(x, 24, .4), (x, 46, .4)], "#8f754f", 2)
                self.line([(x + .6, 24, .4), (x + .6, 46, .4)], "#d0b882", 1)

    def wall_face(self, face, length, height, color, masonry=True):
        self.polygon([face(0, 0), face(length, 0), face(length, height), face(0, height)], color)
        if masonry:
            for index, row in enumerate(range(3, int(height), 3)):
                self.line([face(.5, row), face(length - .5, row)], mix(color, INK, .28), 1)
                for col in range(2 + (index % 2) * 2, int(length), 5):
                    self.line([face(col, row), face(col + .2, row + min(2.5, height - row))],
                              mix(color, INK, .3), 1)
        for col in range(1, int(length), 2):
            end = self.rng.uniform(.8, min(4.5, height))
            self.line([face(col, .3), face(col + .2, end)], mix(color, INK, .4), 1)

    def opening(self, face, offset, z, width, height):
        arch = [(offset - width / 2, z), (offset - width / 2, z + height - width / 2)]
        for index in range(9):
            angle = math.pi - index * math.pi / 8
            arch.append((offset + math.cos(angle) * width / 2,
                         z + height - width / 2 + math.sin(angle) * width / 2))
        arch.append((offset + width / 2, z))
        rim = [(offset + (x - offset) * 1.21, z + (y - z) * 1.1) for x, y in arch]
        self.polygon([face(x, y) for x, y in rim], "#dac69b", INK, 1)
        self.polygon([face(x, y) for x, y in arch], "#392f27", None)

    def roof_slope(self, corner, across, peak, color, d, rise):
        def p(u, v):
            return corner + across * u, peak + d * v, rise[0] + (rise[1] - rise[0]) * u

        self.polygon([p(0, 0), p(1, 0), p(1, 1), p(0, 1)], color)
        for index in range(1, 9):
            u = index / 9
            self.line([p(u, .015), p(u, .985)], mix(color, INK, .36), 1)
            for column in range(1, max(2, round(d * .68))):
                v = (column - .45 * (index % 2)) / max(2, round(d * .68))
                self.line([p(u, v), p(u + .093, v)], mix(color, INK, .39), 1)
        self.line([p(.03, 0), p(.03, 1)], mix(color, "#e1bc81", .52), 2)

    def house(self, x, y, w, d, h, style="timber", tone=0):
        right = lambda u, z: (x + w, y + u, z)
        front = lambda u, z: (x + u, y + d, z)
        wall = ("#dfc99e", "#aa8960") if style == "timber" else STONE
        self.polygon([(x, y + d, .1), (x + w + 5, y + d + 3, .1),
                      (x + w + 6, y, .1), (x + w, y, .1)], "#8a7a51", None)
        self.wall_face(right, d, h, wall[1], style != "timber")
        self.wall_face(front, w, h, wall[0], style != "timber")
        ridge = h + w * .57
        self.polygon([front(0, h), front(w, h), front(w / 2, ridge)], wall[0])
        if style == "timber":
            for face, size in ((right, d), (front, w)):
                for z in (h * .52, h - .4):
                    self.line([face(0, z), face(size, z)], "#644832", 2)
                for u in (size * .14, size * .85):
                    self.line([face(u, .1), face(u, h)], "#715036", 2)
                self.line([face(size * .15, h * .53), face(size * .37, h - 1)], "#715036", 2)
            self.line([front(w / 2, h), front(w / 2, ridge - .5)], "#715036", 2)
        self.opening(front, w * .52, .2, max(1.35, w * .16), min(4, h * .46))
        for u in (.24, .72):
            self.opening(right, d * u, h * .57, 1.1, 2.15)
        if w > 8:
            self.opening(front, w * .5, h + .55, 1.45, 2.5)
        shades = (ROOF, ("#b47a50", "#8e5339"), ("#a35b44", "#7c493b"),
                  ("#96805b", "#6e644a"), ("#9f7457", "#754f3a"))
        colors = shades[tone % len(shades)]
        self.roof_slope(x + w / 2, -w * .54, y - .5, colors[0], d + 1.3, (ridge, h - .2))
        self.roof_slope(x + w / 2, w * .54, y - .5, colors[1], d + 1.3, (ridge, h - .2))
        self.line([(x + w / 2, y - .5, ridge), (x + w / 2, y + d + .8, ridge)], "#db9d73", 2)
        if w > 9 and tone % 2:
            cx, cy = x + w * .67, y + d * .3
            self.block(cx, cy, 1.9, 1.7, h + w * .46 + 2, base=h + w * .27,
                       colors=("#bb9b73", "#927151"), crenel=False)

    def block(self, x, y, w, d, h, base=0, colors=STONE, crenel=False):
        right = lambda u, z: (x + w, y + u, z + base)
        front = lambda u, z: (x + u, y + d, z + base)
        self.wall_face(right, d, h - base, colors[1])
        self.wall_face(front, w, h - base, colors[0])
        self.polygon([(x, y, h), (x + w, y, h), (x + w, y + d, h), (x, y + d, h)], "#b09871")
        if crenel:
            for face, length, light in (
                (lambda u, z: (x + u, y, z), w, "#a98e6b"),
                (lambda u, z: (x, y + u, z), d, "#c8ac83"),
                (lambda u, z: (x + w, y + u, z), d, colors[1]),
                (lambda u, z: (x + u, y + d, z), w, colors[0]),
            ):
                self.battlements(face, length, h, light)
        return front, right

    def battlements(self, face, length, z, color):
        total = max(1, round(length / 4))
        for index in range(total):
            left = length * index / total + .18
            right = min(length - .08, left + length / total * .61)
            self.polygon([face(left, z), face(right, z), face(right, z + 2.5),
                          face(left, z + 2.5)], color, INK, 1)
            self.line([face(left, z + 2.5), face(right, z + 2.5)], "#e2c99e", 2)

    def tower(self, x, y, w, h, cap, flag=False):
        x, y = x - w / 2, y - w / 2
        front, right = self.block(x, y, w, w, h, crenel=not cap)
        for face in (front, right):
            for z in (h * .38, h * .74):
                self.opening(face, w / 2, z, 1.4 if w < 13 else 2.1, 3.4)
            self.line([face(0, h - 1), face(w, h - 1)], "#ecce9f", 2)
        if cap:
            eave = w * .58
            peak = (x + w / 2, y + w / 2, h + w * 1.02)
            corners = [(peak[0] - eave, peak[1] - eave, h),
                       (peak[0] + eave, peak[1] - eave, h),
                       (peak[0] + eave, peak[1] + eave, h),
                       (peak[0] - eave, peak[1] + eave, h)]
            for a, b, color in ((corners[1], corners[2], ROOF[1]), (corners[2], corners[3], ROOF[0])):
                self.polygon([a, b, peak], color)
                for i in range(1, 12):
                    t = i / 12
                    p = tuple(j + (k - j) * t for j, k in zip(a, b))
                    self.line([p, peak], mix(color, INK, .36), 1)
                for i in range(1, 9):
                    t = i / 9
                    self.line([tuple(j + (k - j) * t for j, k in zip(corner, peak))
                               for corner in (a, b)], mix(color, "#d5a77f", .33), 1)
            self.line([corners[2], peak], "#d69970", 2)
            self.line([peak, (peak[0], peak[1], peak[2] + 1.8)], "#c39a55", 2)
        else:
            peak = (x + w / 2, y + w / 2, h + 2)
        if flag:
            self.banner(*peak, length=12)

    def banner(self, x, y, z, length=14):
        top = z + length
        self.line([(x, y, z), (x, y, top + 1)], "#503c2b", 3)
        self.polygon([(x, y, top), (x + length * .62, y, top - 1),
                      (x + length, y, top + .3), (x + length * .76, y, top - 3.7),
                      (x + length, y, top - 7), (x + length * .58, y, top - 6.5),
                      (x, y, top - 7.3)], "#863f35")
        self.line([(x + 1, y, top - 1.5), (x + length * .57, y, top - 2.5),
                   (x + length * .9, y, top - 1.1)], "#c69963", 1)

    def tree(self, x, y, size):
        px, py = self.point(x, y)
        self.draw.ellipse((px - size, py - 4, px + size * 2.1, py + 4), "#8f8457")
        self.line([(x, y, 0), (x, y, size * .73)], "#594530", 3)
        for dx, dy, z, width, color in (
            (0, 0, .68, 1, GREENS[1]), (1, 0, .95, .82, GREENS[0]),
            (-1, 0, 1.13, .57, GREENS[2]),
        ):
            cx, cy = self.point(x + dx, y + dy, size * z)
            r = size * width
            pts = []
            for index in range(17):
                theta = index * math.tau / 17
                rad = r * self.rng.uniform(.83, 1.12)
                pts.append((cx + math.cos(theta) * rad, cy + math.sin(theta) * rad * .79))
            self.draw.polygon(pts, color)
            self.draw.line(pts + pts[:1], "#566044", 1)
            for _ in range(15):
                a, b = self.rng.uniform(-.6, .6), self.rng.uniform(-.5, .5)
                self.draw.line([(cx + a * r, cy + b * r), (cx + (a + .12) * r, cy + (b - .09) * r)],
                               "#66704c", 1)

    def market_stall(self, x, y, color):
        w, d, h = 5, 3.5, 3.3
        self.polygon([(x, y, .1), (x + w + 2, y + .5, .1),
                      (x + w + 2, y + d + 1, .1), (x, y + d + 1, .1)], "#9f8d60", None)
        for u, v in ((0, 0), (0, d), (w, 0), (w, d)):
            self.line([(x + u, y + v, 0), (x + u, y + v, h)], "#5e4734", 2)
        self.polygon([(x, y + d, 1.5), (x + w, y + d, 1.5), (x + w, y + d, .7),
                      (x, y + d, .7)], "#997145", INK, 1)
        for segment in range(5):
            self.polygon([(x + segment, y, h + 1), (x + segment + 1, y, h + 1),
                          (x + segment + 1, y + d + .5, h), (x + segment, y + d + .5, h)],
                         color if segment % 2 == 0 else "#d7be92", None)
        self.line([(x, y + d + .5, h), (x + w, y + d + .5, h)], "#664b35", 2)

    def church(self, x, y, w, d, h):
        self.house(x, y, w, d, h, "stone", 1)
        self.tower(x + w * .29, y + d * .78, w * .48, h * 1.76, True)
        self.tower(x + w * .88, y + d * .73, w * .43, h * 1.68, True)
        x, y, z = x + w / 2, y + d * .44, h + w * .57
        self.line([(x, y, z), (x, y, z + 4)], "#594632", 2)
        self.line([(x - 1.4, y, z + 2.8), (x + 1.4, y, z + 2.8)], "#594632", 2)

    def city(self, w, d, size):
        self.ground(w, d)
        thickness = 3.4
        tower_w = (9, 11, 12)[size]
        wall_h = (8, 9, 11)[size]
        self.block(0, 0, w, thickness, wall_h, crenel=True)
        self.block(0, 0, thickness, d, wall_h, crenel=True)
        self.tower(1, 1, tower_w, wall_h + 6, True)
        street = int(w * .54)
        for off, color in ((-4, "#917d52"), (-3, "#c5ac7c")):
            self.polygon([(street + off, 1, .2), (street - off, 1, .2),
                          (street - off, d + 8, .2), (street + off, d + 9, .2)], color, None)
        self.polygon([(6, d * .5, .2), (w - 5, d * .47, .2), (w - 5, d * .62, .2),
                      (6, d * .66, .2)], "#cab586", None)
        for _ in range(w * 2):
            x = street + self.rng.uniform(-2.8, 2.8)
            y = self.rng.uniform(3, d + 7)
            self.line([(x, y, .3), (x + .7, y, .3)], "#a28a62", 1)

        items = []
        church_w = (12, 17, 25)[size]
        church_x = street + (5, 6, 7)[size]
        church_y = (8, 12, 12)[size]
        church_d = (16, 23, 30)[size]
        church_h = (12, 16, 20)[size]
        items.append((church_x + church_y + church_w + church_d - 3,
                      self.church, (church_x, church_y, church_w, church_d, church_h)))
        step = (14, 14, 15)[size]
        for x_slot in range(7, w - 9, step):
            for y_slot in range(7, d - 9, step):
                x = x_slot + self.rng.uniform(-1, 1)
                y = y_slot + self.rng.uniform(-1, 1)
                house_w = self.rng.uniform(7, min(12, w - x - 5))
                house_d = self.rng.uniform(7, min(12, d - y - 5))
                if (x + house_w > street - 4 and x < street + 4
                        or y < d * .61 and y + house_d > d * .5
                        or x < church_x + church_w + 2 and x + house_w > church_x - 2
                        and y < church_y + church_d + 2 and y + house_d > church_y - 2):
                    continue
                args = (x, y, house_w, house_d, self.rng.uniform(7, 13),
                        self.rng.choice(("timber", "timber", "stone")), self.rng.randrange(5))
                items.append((x + y + house_w + house_d, self.house, args))
        for idx, (x, y) in enumerate(((street - 12, d * .52), (street + 6, d * .52),
                                      (street - 15, d * .57), (street + 13, d * .57))[:size + 2]):
            items.append((x + y + 8, self.market_stall, (x, y, ("#a56243", "#79846e")[idx % 2])))
        if size == 2:
            for args in ((12, 38, 6, 9, 8, "timber", 1), (36, 36, 9, 7, 10, "stone", 2),
                         (70, 50, 8, 11, 12, "timber", 0), (81, 51, 9, 8, 10, "timber", 1),
                         (64, 69, 7, 10, 11, "stone", 4), (86, 72, 10, 7, 9, "timber", 2)):
                x, y, hw, hd, *_ = args
                items.append((x + y + hw + hd, self.house, args))
        for x, y, s in ((8, d * .52, 4), (w - 10, d * .55, 5), (street - 8, d - 9, 4)):
            items.append((x + y + 1, self.tree, (x, y, s)))
        for _, fn, args in sorted(items, key=lambda item: item[0]):
            fn(*args)
        self.block(w - thickness, 0, thickness, d, wall_h, crenel=True)
        self.block(0, d - thickness, w, thickness, wall_h, crenel=True)
        for x, y, covered in ((1, d - 1, True), (w - 1, 1, True), (w - 1, d - 1, size != 1)):
            self.tower(x, y, tower_w, wall_h + 6, covered, size == 2 and y < 2)
        if size == 2:
            self.tower(w - 1, d * .48, tower_w - 2, wall_h + 4, False)
            self.tower(w * .24, d - 1, tower_w - 3, wall_h + 3, False)
        gate_x = street - 1.9
        face, side = self.block(gate_x - 5, d - 4, 14, 6, wall_h + 4, crenel=True)
        self.opening(face, 7, 0, 5.3, 7.9)
        self.opening(side, 3, wall_h - 1, 1, 2)
        self.line([(gate_x - .3, d + 2.1, .2), (gate_x - .3, d + 8, .2)], "#dbc698", 2)
        self.tree(w + 6, d - 7, 4.5)

    def castle(self):
        self.ground(67, 51)
        self.block(4, 4, 59, 4, 10, crenel=True)
        self.block(4, 4, 4, 43, 10, crenel=True)
        self.tower(5, 5, 11, 19, False)
        self.house(12, 10, 17, 15, 13, "stone", 3)
        self.tower(37, 17, 22, 38, False, True)
        self.house(40, 26, 13, 12, 11, "stone", 0)
        self.block(59, 4, 4, 43, 11, crenel=True)
        self.block(4, 44, 59, 4, 11, crenel=True)
        for args in ((62, 5, 12, 18, True), (4, 46, 12, 21, True), (62, 47, 14, 21, False)):
            self.tower(*args)
        face, _ = self.block(23, 42, 15, 8, 17, crenel=True)
        self.opening(face, 7.5, 0, 6, 9)
        self.tree(54, 53, 5)
        self.tree(12, 55, 4)

    def village(self):
        self.ground(56, 42, cultivated=True)
        self.polygon([(5, 38, .2), (11, 42, .2), (49, 2, .2), (42, 1, .2)], "#c5ab7c", None)
        self.tree(8, 8, 5)
        self.tree(48, 7, 5.5)
        self.house(22, 0, 11, 12, 9, "timber", 3)
        self.house(36, 7, 11, 10, 8, "timber", 1)
        self.house(5, 19, 13, 11, 10, "timber", 4)
        self.house(18, 19, 9, 9, 7, "timber", 0)
        self.house(13, 34, 12, 11, 8, "timber", 3)
        self.tree(25, 45, 4)
        self.tree(4, 37, 4.5)

    def soldier(self, x, y, step, color):
        # Tiny individual poses keep the silhouette recognisably in motion.
        px, py = self.point(x, y)
        self.draw.ellipse((px - 7, py - 3, px + 18, py + 5), (73, 62, 43, 84))
        self.line([(x + step, y, 0), (x, y, 4.9)], "#41332a", 5)
        self.line([(x - step, y + 2, 0), (x + .5, y, 4.9)], "#69503b", 5)
        self.polygon([(x - 1.4, y, 4.2), (x + 1.8, y, 4.7), (x + 1, y, 10.1),
                      (x - 1.6, y, 10.1)], color)
        self.line([(x - 1, y, 6.6), (x + 1.6, y, 7.1)], "#ba9d68", 2)
        self.line([(x + 1.5, y, 9.3), (x + 3.1, y, 7.4), (x + 4, y, 8)], "#67513a", 4)
        self.line([(x + 4.1, y, 4), (x + 4.1, y, 16)], "#674b33", 2)
        self.polygon([(x + 4.1, y, 18), (x + 3.5, y, 15.5),
                      (x + 4.7, y, 15.5)], "#a6aa98", INK, 1)
        self.polygon([(x - 2.6, y + .8, 9.7), (x + .1, y + .8, 9.1),
                      (x - .1, y + .8, 6.8), (x - 1.5, y + .8, 5.1),
                      (x - 2.9, y + .8, 7.1)], "#a16c46", INK, 2)
        self.line([(x - 1.4, y + .8, 9.1), (x - 1.6, y + .8, 6.6)], "#dbc599", 2)
        hx, hy = self.point(x - .1, y, 11)
        self.draw.ellipse((hx - 3, hy - 4, hx + 3, hy + 2), "#b9956c", INK, 1)
        self.draw.polygon([(hx - 4, hy), (hx - 3, hy - 4), (hx, hy - 7),
                           (hx + 3, hy - 4), (hx + 4, hy)], "#a6a397", INK)
        self.draw.line([(hx - 3, hy - 1), (hx + 2, hy - 2)], "#e1d3af", 1)

    def army(self):
        soldiers = sorted((x + y, x + self.rng.uniform(-.9, .9), y)
                          for x in range(0, 42, 7) for y in range(0, 19, 8))
        for index, (_, x, y) in enumerate(soldiers):
            self.soldier(x, y, -2.3 if index % 2 else 2.7,
                         ("#8b4e37", "#727c68", "#a47c51")[index % 3])
            if index == 8:
                self.banner(x + 2, y, 6, 19)

    def save(self, name, width, ground_anchor):
        box = self.image.getchannel("A").getbbox()
        cropped = self.image.crop(box)
        # Keep a uniform safety gutter for the texture sampler.
        resized = cropped.resize((width - 8, round(cropped.height * (width - 8) / cropped.width)),
                                 Image.Resampling.LANCZOS)
        sprite = Image.new("RGBA", (width, resized.height + 8))
        sprite.paste(resized, (4, 4))
        file = OUT / f"{name}.png"
        sprite.save(file, optimize=True)
        px, py = self.point(*ground_anchor)
        pivot = [
            round(4 + (px - box[0]) * resized.width / cropped.width, 2),
            round(4 + (py - box[1]) * resized.height / cropped.height, 2),
        ]
        return {
            "id": name,
            "url": f"./assets/{name}.png",
            "logicalBounds": [0, 0, *sprite.size],
            "alphaBounds": list(sprite.getchannel("A").getbbox()),
            "groundPivotPixels": pivot,
            "sha256": hashlib.sha256(file.read_bytes()).hexdigest(),
        }


def main():
    records = []
    for index, (name, w, d, width) in enumerate((
        ("small", 55, 47, 420), ("medium", 77, 62, 510), ("large", 103, 87, 600),
    )):
        sprite = Engraving(31 + index)
        sprite.city(w, d, index)
        records.append(sprite.save(name, width, (w / 2, d / 2)))
    for index, (name, width, anchor) in enumerate((
        ("castle", 420, (33.5, 25.5)), ("village", 320, (28, 21)), ("army", 270, (17.5, 8)),
    )):
        sprite = Engraving(73 + index)
        getattr(sprite, name)()
        records.append(sprite.save(name, width, anchor))
    manifest = {
        "version": 1,
        "provenance": "Original Kronland illustrations. No imported artwork.",
        "source": "art/render_sprites.py",
        "rights": "Project licensing pending owner decision.",
        "period": "Central Europe circa 1250, generic stylistic studies",
        "detailLevel": "regional",
        "light": "upper left",
        "assets": records,
    }
    (OUT / "sprite-manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
