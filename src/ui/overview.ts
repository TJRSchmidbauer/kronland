import { sites } from "../data/atlas";

export function overview(button: HTMLButtonElement) {
  const box = document.createElement("i");
  button.append(box);
  for (const { x, y } of sites) {
    const dot = document.createElement("b");
    dot.style.left = (x / 1536) * 100 + "%";
    dot.style.top = (y / 1024) * 100 + "%";
    button.append(dot);
  }
  return {
    bind(center: (x: number, y: number) => void) {
      button.onclick = (event) => {
        const { left, top } = button.getBoundingClientRect();
        if (!event.detail) center(768, 512);
        else
          center(
            (1536 * (event.clientX - left - button.clientLeft)) / button.clientWidth,
            (1024 * (event.clientY - top - button.clientTop)) / button.clientHeight,
          );
      };
    },
    update(x: number, y: number, z: number) {
      box.style.left = (-100 * x) / (z * 1536) + "%";
      box.style.top = (-100 * y) / (z * 1024) + "%";
      box.style.width = (100 * innerWidth) / (z * 1536) + "%";
      box.style.height = (100 * innerHeight) / (z * 1024) + "%";
    },
  };
}
