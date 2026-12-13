"""Draw the original Kronland canvas wagon. Run with Python and Pillow."""
from pathlib import Path
from math import cos, sin, tau
from PIL import Image, ImageDraw

scale = 3
ink = "#433527"
image = Image.new("RGBA", (144 * scale, 79 * scale))
draw = ImageDraw.Draw(image)


def points(vertices):
    return [(round(x * scale), round(y * scale)) for x, y in vertices]


def line(vertices, color=ink, width=1.1):
    draw.line(points(vertices), fill=color, width=round(width * scale), joint="curve")


def polygon(vertices, color, outline=ink):
    draw.polygon(points(vertices), fill=color)
    if outline:
        line([*vertices, vertices[0]], outline)


def ellipse(box, color, outline=None, width=1):
    draw.ellipse(tuple(round(value * scale) for value in box),
                 fill=color, outline=outline, width=round(width * scale))


def wheel(x, y, rx, ry):
    ellipse((x-rx, y-ry, x+rx, y+ry), "#8f7353", ink, 2)
    ellipse((x-rx+2, y-ry+2, x+rx-2, y+ry-2), "#b09668", ink, 1)
    for i in range(8):
        angle = tau*i/8
        line([(x, y), (x+(rx-2)*cos(angle), y+(ry-2)*sin(angle))], "#5e4430", .9)
    ellipse((x-2, y-2, x+2, y+2), "#dcc599", ink)


ellipse((6, 48, 139, 75), (50, 37, 19, 53))
ellipse((24, 55, 119, 71), (50, 37, 19, 51))
wheel(23, 48, 8, 11)
wheel(57, 55, 8, 11)
polygon([(12, 41),(60, 34),(78, 42),(32, 54)], "#6e5038")
polygon([(16, 30),(65, 27),(80, 36),(76, 49),(30, 58),(13, 47)], "#a4784b")
polygon([(30, 42),(80, 36),(76, 49),(30, 58)], "#84603f")
for y in (45, 50, 54):
    line([(31,y),(75,y-8)], "#4e3a27", .8)

# Curved cloth over the cargo
polygon([(10, 35),(12, 23),(19, 16),(55, 11),(67, 14),(73, 21),
         (76, 37),(31, 45),(17, 40)], "#d6c296")
polygon([(10,35),(12,23),(19,16),(29,18),(33,26),(31,45),(17,40)], "#bc9a67")
polygon([(19,37),(20,28),(24,24),(27,28),(27,42)], "#5b4632")
for x in (29, 39, 49, 59, 67):
    line([(x,19),(x+3,25),(x+5,37)], "#947548", .75)
for x in range(36, 74, 4):
    line([(x,36-(x-36)*.15),(x+1,40-(x-36)*.14)], "#8e754e", .7)
line([(16,34),(17,24),(21,20),(25,20),(29,25),(30,42)], "#e7d4a3")
wheel(32, 57, 9, 12)
wheel(70, 53, 9, 13)

# Driver, draft shaft and single horse
polygon([(73,30),(77,24),(83,27),(87,36),(83,43),(76,39)], "#665a3e")
ellipse((76,19,83,27), "#b48760", ink)
polygon([(75,24),(74,20),(78,16),(83,18),(84,21)], "#6d4438")
line([(83,31),(91,36),(114,28)], ink)
line([(73,49),(98,52),(114,43)], "#6d5035", 2)
polygon([(91,52),(94,60),(92,66),(88,66),(90,59),(86,53)], "#74553e")
polygon([(117,44),(119,53),(126,57),(126,61),(122,60),(114,53),(112,45)], "#684a36")
polygon([(92,43),(90,49),(91,55),(85,56),(80,52),(86,48),(86,44)], "#503c2f")
polygon([(90,41),(99,38),(108,39),(116,31),(120,23),(125,22),
         (129,28),(138,33),(134,38),(125,34),(120,42),(118,51),
         (106,57),(94,55),(86,49)], "#9b6b46")
polygon([(121,25),(119,17),(124,20),(126,24),(128,18),(130,26)], "#79553c")
polygon([(119,23),(115,28),(112,35),(111,42),(115,37),(121,28)], "#58402e")
polygon([(95,51),(95,57),(100,63),(99,68),(95,67),(96,64),(90,58),(90,51)], "#a3784f")
polygon([(114,49),(116,55),(110,60),(111,66),(106,66),(105,59),(109,54),(109,48)], "#b08254")
line([(92,45),(102,44),(109,47),(116,46)], "#c59564")
line([(105,40),(107,54)], "#624631", 1.8)
line([(113,37),(119,43)], "#5b4530", 1.3)
line([(125,27),(129,33),(135,34)], "#57402e", 1)
ellipse((127,27,129,29), "#3c2b21")
line([(91,53),(107,49),(116,43)], "#896441", 1.5)
for x in range(94, 114, 3):
    line([(x,51),(x+2,49)], "#79573a", .65)

target = Path(__file__).resolve().parents[2] / "public/assets/wagon.png"
image.save(target, optimize=True)
