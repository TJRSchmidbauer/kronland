import { corridors } from "../data/corridors";

export function corridorControls(
  panel: HTMLElement,
  button: HTMLButtonElement,
  highlight: (visible: boolean, id: string) => void,
) {
  const picker = panel.querySelector("select")!;
  const text = panel.querySelector("[data-corridor-note]")!;
  const citation = panel.querySelector("[data-corridor-source]")!;

  picker.add(new Option("Alle Verbindungen", ""));
  for (const corridor of corridors)
    picker.add(new Option(corridor.name, corridor.id));

  function update() {
    const corridor = corridors.find(({ id }) => id === picker.value);
    text.textContent = corridor?.claim ?? "";
    citation.replaceChildren();
    if (corridor) {
      for (const content of [
        corridor.period,
        corridor.source + " · " + corridor.locator,
        corridor.limit,
      ]) {
        const line = document.createElement("li");
        line.textContent = content;
        citation.append(line);
      }
    }
    highlight(!panel.hidden, picker.value);
  }

  function show(active: boolean) {
    panel.hidden = !active;
    button.setAttribute("aria-expanded", String(active));
    update();
  }

  button.onclick = () => show(panel.hidden);
  picker.onchange = update;
  return { close: () => show(false) };
}
