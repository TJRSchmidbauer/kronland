import { overview } from "../ui/overview";
import sources from "../../data/history/sources.json";
import { atlas } from "../render/atlas";
import { sites } from "../data/atlas";
import { offlineStatus } from "../persistence/offline";
import { startApp } from "./bootstrap";
import { camera } from "../input/camera";
import { world } from "../render/world";

const get = (selector: string) =>
  document.querySelector<HTMLElement>(selector)!;
const mount = get("#app");

async function start() {
  const app = await startApp(mount);
  const map = await world();
  const sheet = await atlas();
  sheet.layer.visible = false;
  app.stage.addChild(map.layer, sheet.layer);
  const picker = document.querySelector<HTMLSelectElement>("#place")!;
  picker.add(new Option("Ort auswählen", ""));
  for (const { place } of [...sites].sort((a, b) =>
    a.place.name.localeCompare(b.place.name, "de"),
  ))
    picker.add(new Option(place.name, place.id));
  const inAtlas = () => sheet.layer.visible;
  const mini = document.querySelector<HTMLButtonElement>("#overview")!;
  const locator = overview(mini);
  function layout() {
    if (inAtlas()) sheet.layout();
    invalidate();
  }
  let paused = false,
    seconds = 0;
  function invalidate() {
    if (paused || inAtlas()) app.render();
  }
  const panel = get("aside");
  function select(x: number, y: number, index = sheet.hit(x, y)) {
    const town = inAtlas() ? sheet.select(index) : map.select(x, y);
    picker.value = town?.id ?? "";
    invalidate();
    panel.hidden = !town;
    mini.hidden = !inAtlas() || !!town;
    panel.scrollTop = 0;
    if (!town) return;
    if (inAtlas() && map.layer.scale.x < 1.6)
      view.zoom(1.75 / map.layer.scale.x);
    const target = inAtlas()
      ? { ...sites[index]!, width: 35 }
      : map.positionOf(town.id);
    const bottom =
      map.layer.y + (target.y + target.width * 0.34 + 35) * map.layer.scale.y;
    if (inAtlas() || bottom > window.innerHeight - 80)
      view.center(
        target.x + (window.innerWidth * 0.13) / map.layer.scale.x,
        target.y,
      );
    get("h2").textContent = town.name;
    get("aside p").textContent =
      town.region + " · Lage und Stadtbild schematisch. Herrschaft ungeprüft.";
    const claim = town.existence;
    const source = sources.sources.find((s) => s.id === claim.sourceId)!;
    const citation = document.createElement("details");
    const summary = document.createElement("summary");
    summary.textContent = "Ortsbeleg · " + claim.confidence;
    citation.append(
      summary,
      document.createTextNode(
        source.title + " · " + claim.locator + " · " + claim.validity,
      ),
    );
    get("#evidence").replaceChildren(
      document.createTextNode(claim.value),
      citation,
    );
    get("aside p:last-child").textContent = town.researchQuestion;
  }
  const view = camera(
    app.canvas,
    (x, y, scale) => {
      for (const layer of [sheet.layer, map.layer]) {
        layer.position.set(x, y);
        layer.scale.set(scale);
      }
      if (inAtlas()) locator.update(x, y, scale);
      layout();
    },
    select,
  );
  locator.bind((x, y) => {
    select(-1, -1);
    if (sheet.layer.scale.x < 1.6) view.zoom(1.75 / sheet.layer.scale.x);
    view.center(x, y);
  });
  get("aside button").onclick = () => select(-1, -1);
  picker.onchange = () =>
    select(
      -1,
      -1,
      sites.findIndex((s) => s.place.id === picker.value),
    );
  get("#atlas").onclick = () => {
    select(-1, -1);
    sheet.layer.visible = !inAtlas();
    map.layer.visible = !inAtlas();
    get("#atlas").textContent = inAtlas()
      ? "Zum Donaugebiet"
      : "Atlas · 49 Orte";
    get("header span").textContent = inAtlas()
      ? "Mitteleuropa · 1250"
      : "Donaugebiet · 1250";
    picker.hidden = mini.hidden = !inAtlas();
    mount.classList.toggle("atlas", inAtlas());
    if (inAtlas()) app.stop();
    else if (!paused) app.start();
    view.zoom(0.25);
    layout();
  };
  for (const id of ["season", "night"]) {
    const button = get("#" + id);
    button.onclick = () => {
      const active = mount.classList.toggle(id);
      button.setAttribute("aria-pressed", String(active));
      if (id === "night") map.lights.visible = active;
      if (id === "season") {
        sheet.autumn(active);
        mini.classList.toggle("autumn", active);
      }
      invalidate();
    };
  }
  get("#plus").onclick = () => view.zoom(1.35);
  get("#minus").onclick = () => view.zoom(1 / 1.35);
  get("#mode").onclick = () => {
    sheet.politics.visible = map.politics.visible = !map.politics.visible;
    invalidate();
    get("#mode").textContent = map.politics.visible
      ? "Testgebiete · zur Landschaft"
      : "Politische Ansicht";
  };
  function pause(value: boolean) {
    paused = value;
    if (value || inAtlas()) app.stop();
    else app.start();
    get("#pause").textContent = value ? "Weiter" : "Pause";
  }
  get("#restart").onclick = () => location.reload();
  app.canvas.addEventListener("webglcontextlost", () => {
    pause(true);
    get("#lost").hidden = false;
  });
  app.canvas.addEventListener("webglcontextrestored", () => {
    get("#lost").hidden = true;
    requestAnimationFrame(invalidate);
  });
  get("#pause").onclick = () => pause(!paused);
  document.addEventListener("visibilitychange", () => {
    if (document.hidden) pause(true);
  });
  let reduced = matchMedia("(prefers-reduced-motion: reduce)").matches;
  try {
    const saved = localStorage.getItem("motion.v1");
    if (saved !== null) reduced = saved === "true";
  } catch {
    /* optional */
  }
  function applyMotion() {
    get("#motion").setAttribute("aria-pressed", String(reduced));
    app.ticker.maxFPS = reduced ? 30 : 60;
    map.animate(seconds, reduced);
    invalidate();
  }
  applyMotion();
  get("#motion").onclick = () => {
    reduced = !reduced;
    applyMotion();
    try {
      localStorage.setItem("motion.v1", String(reduced));
    } catch {
      /* optional */
    }
  };
  app.ticker.add((t) => {
    if (paused || inAtlas()) return;
    seconds += t.deltaMS / 1000;
    map.animate(seconds, reduced);
    invalidate();
  });
  document
    .querySelectorAll("button")
    .forEach((button) => (button.disabled = false));
  if (import.meta.env.PROD && "serviceWorker" in navigator) {
    const status = get("#offline");
    status.textContent = "Offline-Prüfung läuft";
    const timeout = window.setTimeout(() => {
      status.textContent = "Offline-Status ungeklärt";
    }, 30000);
    try {
      status.textContent = await offlineStatus();
    } catch {
      status.textContent = "Offline nicht verfügbar";
    } finally {
      clearTimeout(timeout);
    }
  }
}
void start().catch((error) => {
  mount.textContent =
    "Karte konnte nicht geladen werden. Bitte WebGL und lokale Ressourcen prüfen.";
  console.error(error);
});
