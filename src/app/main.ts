import { startApp } from './bootstrap'

const mount = document.getElementById('app')
if (!mount) throw new Error('Das App-Element fehlt.')

void startApp(mount).catch((error: unknown) => {
  mount.textContent = 'Kronland konnte die Grafik nicht starten. WebGL muss verfügbar sein.'
  console.error(error)
})
