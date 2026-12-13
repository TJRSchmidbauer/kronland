import { Application } from 'pixi.js'
import 'pixi.js/unsafe-eval'

export const canvasSettings = {
  preference: 'webgl',
  backgroundColor: '#d8c9a6',
  antialias: false,
} as const

export async function startApp(mount: HTMLElement): Promise<Application> {
  const app = new Application()
  await app.init({ ...canvasSettings, resizeTo: window })
  app.canvas.setAttribute('aria-label', 'Kronland')
  mount.replaceChildren(app.canvas)
  return app
}
