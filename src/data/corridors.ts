import { project, sites, type Point } from "./atlas";
import records from "../../data/history/corridors.json";

type Anchor = string | [number, number];

const localPoints = new Map<string, Point>(
  sites.map(({ x, y, place }) => [place.id, { x, y }]),
);

export function corridorPoint(anchor: Anchor): Point {
  if (typeof anchor !== "string") return project(...anchor);
  const position = localPoints.get(anchor);
  if (!position) throw new Error("Unbekannter Verkehrsknoten: " + anchor);
  return position;
}

export const corridors = records.map((entry) => ({
  ...entry,
  points: entry.anchors.map((anchor) => corridorPoint(anchor as Anchor)),
}));
