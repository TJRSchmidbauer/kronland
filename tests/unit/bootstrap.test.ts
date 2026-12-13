import { afterEach, describe, expect, it, vi } from 'vitest'

const { canvas, init } = vi.hoisted(() => ({
  canvas: { setAttribute: vi.fn() },
  init: vi.fn<(options: unknown) => Promise<void>>(),
}))

vi.mock('pixi.js', () => ({
  Application: class {
    canvas = canvas
    init = init
  },
}))
vi.mock('pixi.js/unsafe-eval', () => ({}))

import { startApp } from '../../src/app/bootstrap'

afterEach(() => {
  vi.clearAllMocks()
  vi.unstubAllGlobals()
})

describe('Kronland bootstrap', () => {
  it('initializes WebGL and mounts the labeled canvas', async () => {
    const viewport = {}
    vi.stubGlobal('window', viewport)
    const replaceChildren = vi.fn()

    await startApp({ replaceChildren } as unknown as HTMLElement)

    expect(init).toHaveBeenCalledWith(
      expect.objectContaining({ preference: 'webgl', resizeTo: viewport }),
    )
    expect(canvas.setAttribute).toHaveBeenCalledWith('aria-label', 'Kronland')
    expect(replaceChildren).toHaveBeenCalledWith(canvas)
  })

  it('leaves the mount available for error feedback if initialization fails', async () => {
    vi.stubGlobal('window', {})
    const replaceChildren = vi.fn()
    init.mockRejectedValueOnce(new Error('WebGL unavailable'))

    await expect(startApp({ replaceChildren } as unknown as HTMLElement))
      .rejects.toThrow('WebGL unavailable')
    expect(replaceChildren).not.toHaveBeenCalled()
  })
})
