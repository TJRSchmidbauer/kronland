import type history from "../../data/history/places-1250.json";
import register from "../../data/history/sources.json";

type Place = (typeof history.places)[number];
type Reference = { sourceId: string; locator: string };
type Finding = Reference & {
  confidence: string;
  reviewStatus?: string;
  additionalEvidence?: Reference[];
};

const sources = new Map(
  register.sources.map((source) => [source.id, source.title]),
);

function disclosure(label: string, period: string, finding: Finding) {
  const details = document.createElement("details");
  const summary = document.createElement("summary");
  summary.textContent = label;
  const date = document.createElement("small");
  date.className = "finding-date";
  date.textContent = period + " · " + finding.confidence;
  summary.append(date);
  details.append(summary);
  for (const reference of [finding, ...(finding.additionalEvidence ?? [])]) {
    const source = document.createElement("div");
    source.textContent =
      (sources.get(reference.sourceId) ?? reference.sourceId) +
      " · " +
      reference.locator;
    details.append(source);
  }
  if (finding.reviewStatus) {
    const note = document.createElement("div");
    note.className = "finding-meta";
    note.textContent = finding.reviewStatus;
    details.append(note);
  }
  return details;
}

export function showDossier(
  main: HTMLElement,
  additional: HTMLElement,
  place: Place,
) {
  const claim = place.existence;
  const summary = document.createElement("summary");
  summary.textContent = "Ortsbeleg · " + claim.confidence;
  const citation = document.createElement("details");
  citation.append(
    summary,
    document.createTextNode(
      (sources.get(claim.sourceId) ?? claim.sourceId) +
        " · " +
        claim.locator +
        " · " +
        claim.validity,
    ),
  );
  main.replaceChildren(document.createTextNode(claim.value), citation);

  const items = document.createDocumentFragment();
  for (const [label, finding] of [
    ["Historischer Name", place.historicalName],
    ["Rechtsstatus", place.legalStatus],
    ["Rechtsanspruch", place.legalClaim],
    ["Tatsächliche Kontrolle", place.effectiveControl],
    ["Oberherrschaft", place.overlordship],
  ] as const) {
    if (finding)
      items.append(
        disclosure(label + " · " + finding.value, finding.validity, finding),
      );
  }
  for (const finding of place.economicProfiles)
    items.append(
      disclosure("Wirtschaft · " + finding.value, finding.validity, finding),
    );
  for (const finding of place.landmarks)
    items.append(
      disclosure(
        "Bauwerk · " + finding.name,
        finding.constructionPeriod,
        finding,
      ),
    );

  const title = document.createElement("small");
  title.textContent = "Weitere Befunde";
  additional.hidden = !items.childElementCount;
  additional.replaceChildren(title, items);
}
