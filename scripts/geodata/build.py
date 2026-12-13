"""Extract and validate the Natural Earth water layers for the test atlas."""
import argparse
import hashlib
import json
import math
from pathlib import Path
from zipfile import ZipFile

from osgeo import ogr

ROOT = Path(__file__).resolve().parents[2]
SOURCES = Path(__file__).with_name("sources.json")
OUTPUT = ROOT / "src/data/physical.json"

# Inverse of project() in src/data/atlas.ts at the atlas edges.
WEST, SOUTH, EAST, NORTH = 7 - 110 / 94, 52 - (1024 - 130) / 105, 7 + (1536 - 110) / 94, 52 + 130 / 105
RIVER_NAMES = {
    "Rhein", "Main", "Donau", "Inn", "Isar", "Salzach",
    "Elbe", "Moldau", "Oder", "Weichsel", "Po", "Etsch",
}
LAKE_NAMES = {"Bodensee", "Genfersee", "Gardasee", "Balaton"}


def rectangle(west, south, east, north):
    ring = ogr.Geometry(ogr.wkbLinearRing)
    for x, y in ((west, south), (east, south), (east, north), (west, north), (west, south)):
        ring.AddPoint_2D(x, y)
    polygon = ogr.Geometry(ogr.wkbPolygon)
    polygon.AddGeometry(ring)
    return polygon


def parts(geometry, kind):
    if geometry.IsEmpty():
        return
    if geometry.GetGeometryName() == kind:
        yield geometry
        return
    if geometry.GetGeometryName() in {"MULTILINESTRING", "MULTIPOLYGON", "GEOMETRYCOLLECTION"}:
        for index in range(geometry.GetGeometryCount()):
            yield from parts(geometry.GetGeometryRef(index), kind)


def open_archive(directory, source):
    path = (directory / source["file"]).resolve()
    if hashlib.sha256(path.read_bytes()).hexdigest() != source["sha256"]:
        raise ValueError(f"{path.name}: SHA-256 mismatch")
    with ZipFile(path) as archive:
        version = archive.read(f"{path.stem}.VERSION.txt").decode("ascii").strip()
        if version != source["version"]:
            raise ValueError(f"{path.name}: version mismatch ({version})")
    return ogr.Open(f"/vsizip/{path}")


def coordinates(geometry):
    # Round inward at the bounds so the serialized vertices stay on the map.
    precision = 10 ** 6
    limits = [
        (math.ceil(WEST * precision), math.floor(EAST * precision)),
        (math.ceil(SOUTH * precision), math.floor(NORTH * precision)),
    ]
    points = []
    for point in geometry.GetPoints():
        rounded = [
            min(upper, max(lower, round(value * precision))) / precision
            for value, (lower, upper) in zip(point, limits)
        ]
        if not points or rounded != points[-1]:
            points.append(rounded)
    return points


def outer_rings(polygon):
    if polygon.GetGeometryCount() == 1:
        yield coordinates(polygon.GetGeometryRef(0))
        return
    # Cut through an interior ring so islands remain land even though the
    # renderer only accepts exterior rings. Use the same cut for both halves.
    hole_west, hole_east, _, _ = polygon.GetGeometryRef(1).GetEnvelope()
    split = (hole_west + hole_east) / 2
    for west, east in ((WEST, split), (split, EAST)):
        half = polygon.Intersection(rectangle(west, SOUTH, east, NORTH))
        for piece in parts(half, "POLYGON"):
            yield from outer_rings(piece)


def generate(directory):
    clip = rectangle(WEST, SOUTH, EAST, NORTH)
    layers = {"rivers": [], "lakes": [], "sea": []}
    river_names, lake_names = set(), set()
    for source in json.loads(SOURCES.read_text())["archives"]:
        dataset = open_archive(directory, source)
        layer = dataset.GetLayer()
        layer.SetSpatialFilter(clip)
        for feature in layer:
            geometry = feature.GetGeometryRef()
            name = None
            if source["file"].startswith("ne_10m_rivers_"):
                if feature["featurecla"] != "River":
                    continue
                target, kind = "rivers", "LINESTRING"
                name = feature["name_de"] or feature["name"]
            elif source["file"] == "ne_10m_lakes.zip":
                name = feature["name_de"] or feature["name"]
                if name == "IJsselmeer":
                    continue
                target, kind = "lakes", "POLYGON"
            else:
                target, kind = "sea", "POLYGON"

            clipped = geometry.Intersection(clip).SimplifyPreserveTopology(0.005)
            for piece in parts(clipped, kind):
                if target == "rivers":
                    layers[target].append(coordinates(piece))
                    river_names.add(name)
                    continue
                if target == "sea" and piece.GetEnvelope()[0] < 11:
                    # The other basin in this view is the Ligurian Sea.
                    continue
                layers[target].extend(outer_rings(piece))
                if target == "lakes":
                    lake_names.add(name)

    missing = (RIVER_NAMES - river_names) | (LAKE_NAMES - lake_names)
    if missing:
        raise ValueError(f"Missing named water features: {', '.join(sorted(missing))}")
    validate(layers)
    return layers


def validate(layers):
    for name, geometries in layers.items():
        if not geometries:
            raise ValueError(f"No {name} geometry")
        for index, points in enumerate(geometries):
            if any(not (WEST <= x <= EAST and SOUTH <= y <= NORTH) for x, y in points):
                raise ValueError(f"{name}[{index}] has coordinates outside the atlas")
            if name == "rivers":
                if len(set(map(tuple, points))) < 2:
                    raise ValueError(f"{name}[{index}] has no length")
                continue
            if len(points) < 4 or points[0] != points[-1]:
                raise ValueError(f"{name}[{index}] is not a closed polygon ring")
            ring = ogr.Geometry(ogr.wkbLinearRing)
            for x, y in points:
                ring.AddPoint_2D(x, y)
            polygon = ogr.Geometry(ogr.wkbPolygon)
            polygon.AddGeometry(ring)
            if not polygon.IsValid() or polygon.GetArea() <= 0:
                raise ValueError(f"{name}[{index}] is not a valid polygon")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive_directory", type=Path)
    parser.add_argument("--check", action="store_true", help="compare with the committed output")
    args = parser.parse_args()
    ogr.UseExceptions()
    layers = generate(args.archive_directory)
    # Keep one feature per line for diff review.
    sections = []
    for name, geometries in layers.items():
        features = ",\n".join(f"    {json.dumps(points, separators=(',', ':'))}" for points in geometries)
        sections.append(f'  "{name}": [\n{features}\n  ]')
    content = "{\n" + ",\n".join(sections) + "\n}\n"
    if args.check:
        if OUTPUT.read_text() != content:
            parser.exit(1, f"{OUTPUT} differs from regenerated data\n")
    else:
        OUTPUT.write_text(content)
    print(", ".join(f"{name}: {len(geometries)}" for name, geometries in layers.items()))


if __name__ == "__main__":
    main()
