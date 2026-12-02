import { expect, mock, test } from 'claude-code/testing'
import type { On } from 'claude-code'

import { fakeHub } from './hub'

/** Stands for the files, the session and Python beneath the plugin. */
function world(on: On, status: { exitCode: number; stdout: string }) {
  const clock = mock.clock(on, { now: 0 })
  const toasts: string[] = []
  const runs: string[][] = []
  on('session.start', ($, e) => ({ cwd: e.cwd }))
  on('session.cwd', () => ({ value: '/work' }))
  on('fs.read', () => ({ value: JSON.stringify({ name: 'unfold', version: '9.9.9' }) }))
  on('process.run', ($, e) => {
    runs.push([...e.argv])
    return { value: { exitCode: status.exitCode, stdout: status.stdout, stderr: '', isStdoutTruncated: false, isStderrTruncated: false } }
  })
  on('ui.toast', ($, e) => {
    toasts.push(e.text)
    return { value: undefined }
  })
  on('ui.log', () => ({ value: undefined }))
  return { clock, toasts, runs }
}

const start = (session: { start: (input: { cwd: string; surface: 'terminal'; isInteractive: boolean }) => Promise<unknown> }) =>
  session.start({ cwd: '/work', surface: 'terminal', isInteractive: true })

test('with the hub, Unfold says hello with its version and warns once about a bank without an index', async ($, on) => {
  // Guards: the hub not listing Unfold, or a bank whose search cannot work going unreported.
  const hub = fakeHub(on)
  const w = world(on, { exitCode: 0, stdout: JSON.stringify({ needs_build: ['/banks/notes'] }) })
  await start($.session)
  await w.clock.advance(1_500) // the start-up work waits for session.start to return (afterStart)
  for (let i = 0; i < 1_000; i += 1) await Promise.resolve()

  expect(hub.hellos.map(h => h.version)).toEqual(['9.9.9'])
  expect(w.runs[0]?.slice(-1)).toEqual(['/work'])
  expect(hub.notified.length).toBe(1)
  expect(hub.notified[0]?.level).toBe('warning')
  expect(hub.notified[0]?.body).toContain('build_search.py" "/banks/notes"')
  expect(w.toasts).toEqual([])
})

test('with the hub and every index built, Unfold says hello and warns about nothing', async ($, on) => {
  // Guards: a false warning on every session start for banks that are fine.
  const hub = fakeHub(on)
  const w = world(on, { exitCode: 0, stdout: JSON.stringify({ needs_build: [] }) })
  await start($.session)
  await w.clock.advance(1_500) // the start-up work waits for session.start to return (afterStart)
  for (let i = 0; i < 1_000; i += 1) await Promise.resolve()

  expect(hub.hellos.length).toBe(1)
  expect(hub.notified).toEqual([])
})

test('without the hub, the warning falls back to a toast', async ($, on) => {
  // Guards: the warning being lost for people who do not have plugboard.
  const w = world(on, { exitCode: 0, stdout: JSON.stringify({ needs_build: ['/banks/notes'] }) })
  await start($.session)
  await w.clock.advance(1_500) // the start-up work waits for session.start to return (afterStart)
  for (let i = 0; i < 1_000; i += 1) await Promise.resolve()

  expect(w.toasts.length).toBe(1)
  expect(w.toasts[0]).toContain('Unfold: a search index is missing or out of date')
})

test('when the bank check fails, Unfold warns about nothing', async ($, on) => {
  // Guards: a broken Python or bank check turning into a crash or a false warning.
  const hub = fakeHub(on)
  const w = world(on, { exitCode: 1, stdout: '' })
  await start($.session)
  await w.clock.advance(1_500) // the start-up work waits for session.start to return (afterStart)
  for (let i = 0; i < 1_000; i += 1) await Promise.resolve()

  expect(hub.hellos.length).toBe(1)
  expect(hub.notified).toEqual([])
  expect(w.toasts).toEqual([])
})

test('without the hub and every index built, nothing is shown', async ($, on) => {
  // Guards: a toast at every session start for every user who does not have plugboard.
  const w = world(on, { exitCode: 0, stdout: JSON.stringify({ needs_build: [] }) })
  await start($.session)
  await w.clock.advance(1_500)
  for (let i = 0; i < 1_000; i += 1) await Promise.resolve()

  expect(w.runs.length).toBe(1)
  expect(w.toasts).toEqual([])
})
