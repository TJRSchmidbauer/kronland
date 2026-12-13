import { defineConfig } from "vite";
import { VitePWA } from "vite-plugin-pwa";
export default defineConfig({
  base: "./",
  build: { target: "safari16.4" },
  plugins: [
    VitePWA({
      injectRegister: false,
      manifest: {
        name: "Kronland",
        short_name: "Kronland",
        display: "standalone",
        orientation: "landscape",
        theme_color: "#262925",
        background_color: "#262925",
        icons: [192, 512].map((size) => ({
          src: "seal" + size + ".png",
          sizes: size + "x" + size,
          type: "image/png",
        })),
      },
      workbox: {
        clientsClaim: true,
        maximumFileSizeToCacheInBytes: 4 * 1024 * 1024,
        globPatterns: ["**/*.{js,css,html,png,webp,webmanifest}"],
        navigateFallback: "index.html",
      },
    }),
  ],
});
