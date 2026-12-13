// A previous worker may still be serving an older application during an update.
export async function offlineStatus() {
  const workers = navigator.serviceWorker;
  // Do not block a previously installed game on a network update check.
  const current = await workers.getRegistration();
  const expected = new URL("./sw.js", document.baseURI).href;
  const registration =
    current?.active?.scriptURL === expected
      ? current
      : await workers.register("./sw.js");
  if (current === registration && navigator.onLine)
    void current.update().catch(() => {});
  if (!registration.active) await workers.ready;
  if (!workers.controller) {
    await new Promise<void>((resolve) =>
      workers.addEventListener("controllerchange", () => resolve(), {
        once: true,
      }),
    );
  }
  if (registration.waiting || registration.installing)
    return "Aktualisierung ausstehend";
  const script = document.querySelector<HTMLScriptElement>(
    "script[type=module]",
  )!;
  const files = [
    "index.html",
    script.src,
    "terrain/donau.webp",
    "terrain/atlas-summer.webp",
    "terrain/atlas-autumn.webp",
    ...[
      "large",
      "medium",
      "small",
      "castle",
      "army",
      "wagon",
      "village",
      "forest",
      "mountain",
      "terrain",
    ].map((id) => "assets/" + id + ".png"),
    ...Array.from(document.styleSheets, (s) => s.href).filter(
      (url): url is string => !!url,
    ),
  ];
  const entries = await Promise.all(
    files.map((file) => caches.match(file, { ignoreSearch: true })),
  );
  return entries.every((entry) => entry?.ok)
    ? "Offline bereit"
    : "Cache unvollständig";
}
