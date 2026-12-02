/**
 * Unfold's link to plugboard's hub (mods-hub): https://github.com/Dhana009/plugboard
 *
 * Once session start has returned, Unfold says hello to the hub (name and version) and, when a configured bank's
 * search index is missing or out of date, posts one warning naming the banks and the command that rebuilds them.
 * Which banks need a build comes from hooks/bank_status.py, so the bank rules stay in one place. Without the hub,
 * every call below falls back: the hello does nothing and the warning is a toast. The search itself stays in
 * hooks/search_on_prompt.py, a UserPromptSubmit command hook.
 *
 * Contract: plugboard's docs/MOD_CONTRACT.md. Decision: docs/decisions/store-and-build/0025-plug-into-plugboard.md.
 * The hub-client region below is copied from plugboard (MIT, built on claude-mods by Plagemes); never edit it here.
 */
import type { EngineInterface, Register } from 'claude-code'

const MOD = 'unfold'
const STATUS_TIMEOUT_MS = 10_000

/** The version in this plugin's plugin.json. */
async function pluginVersion($: EngineInterface): Promise<string> {
  const manifest = JSON.parse(await $.fs.read(`${$.plugin.root}/.claude-plugin/plugin.json`)) as { version?: unknown }
  return typeof manifest.version === 'string' ? manifest.version : 'unknown'
}

/** The banks whose index is missing or out of date, from hooks/bank_status.py; [] when it cannot tell. */
async function banksNeedingBuild($: EngineInterface): Promise<string[]> {
  const cwd = await $.session.cwd()
  const run = await $.process.run(['python3', `${$.plugin.root}/hooks/bank_status.py`, cwd], { timeoutMs: STATUS_TIMEOUT_MS })
  if (run.exitCode !== 0) return []
  const parsed = JSON.parse(run.stdout) as { needs_build?: unknown }
  if (!Array.isArray(parsed.needs_build)) return []
  return parsed.needs_build.filter((bank): bank is string => typeof bank === 'string')
}

/** Says hello to the hub, then warns once when a bank needs its search index built. */
async function startUp($: EngineInterface): Promise<void> {
  await hubHello($, { version: await pluginVersion($) })
  const banks = await banksNeedingBuild($)
  if (banks.length === 0) return
  const build = `python3 ${JSON.stringify(`${$.plugin.root}/skills/unfold-read/scripts/build_search.py`)}`
  await hubNotify($, {
    level: 'warning',
    title: 'Unfold: a search index is missing or out of date',
    body: banks.map(bank => `${build} ${JSON.stringify(bank)}`).join('\n').slice(0, 2000),
  })
}

export const register: Register = on => {
  on('session.start', async ($, e, next) => {
    afterStart($, MOD, () => startUp($))
    return next(e)
  })
}

// #region @vendored shared/hub-client.ts sha256:6b153e2e759f: edit the source, then run `node scripts/sync-shared.mjs`.
// mods-hub client (docs/MOD_CONTRACT.md): uses the hub when it is installed, keeps working when it is not.

type HubMods = EngineInterface['mods']

/** Publishes an event on the hub's bus; false when there is no hub or it refused the event. */
async function hubPublish($: EngineInterface, input: Parameters<HubMods['publish']>[0]): Promise<boolean> {
  try {
    await $.mods.publish(input)
    return true
  } catch {
    return false
  }
}

/**
 * Routes a notification through the hub (channels, silent, night, presence), or shows it as a toast when there is
 * no hub: `title — body`, for `fallback.timeoutMs` when given (the toast's own option).
 */
async function hubNotify($: EngineInterface, input: Parameters<HubMods['notify']>[0], fallback: { timeoutMs?: number } = {}): Promise<void> {
  try {
    await $.mods.notify(input)
  } catch {
    const text = input.body === undefined || input.body === '' ? input.title : `${input.title} — ${input.body}`
    if (fallback.timeoutMs === undefined) $.ui.toast(text)
    else $.ui.toast(text, { timeoutMs: fallback.timeoutMs })
  }
}

/** The global mode (presence, silent, night, interaction), or undefined when there is no hub. */
async function hubMode($: EngineInterface): Promise<Awaited<ReturnType<HubMods['mode']>> | undefined> {
  try {
    return await $.mods.mode()
  } catch {
    return undefined
  }
}

/** Announces this mod to the hub, with its panel tab when it has one; call once from `session.start`. */
async function hubHello($: EngineInterface, hello: Parameters<HubMods['hello']>[0], tab?: Parameters<HubMods['registerTab']>[0]): Promise<boolean> {
  try {
    await $.mods.hello(hello)
    if (tab !== undefined) await $.mods.registerTab(tab)
    return true
  } catch {
    return false
  }
}

/** Opens the shared panel on this mod's tab; false when there is no hub (open your own pane then). */
async function hubShowTab($: EngineInterface, id: string): Promise<boolean> {
  try {
    return (await $.mods.showTab({ id })).isPlaced
  } catch {
    return false
  }
}

/**
 * Stops, pauses or resumes the automatic work (`control.stop` / `control.pause` / `control.resume`) in this session
 * or, with `scope: 'all'`, in every session; false when there is no hub (stop what you run yourself then).
 */
async function hubStop($: EngineInterface, input: Parameters<HubMods['stop']>[0]): Promise<boolean> {
  try {
    await $.mods.stop(input)
    return true
  } catch {
    return false
  }
}

/** Puts a fact on the hub's blackboard as `<this mod>.<name>`; false when there is no hub or it refused the fact. */
async function hubShareFact($: EngineInterface, input: Parameters<HubMods['share']>[0]): Promise<boolean> {
  try {
    await $.mods.share(input)
    return true
  } catch {
    return false
  }
}

/** A fact from the hub's blackboard by its full key (`stack-detector.stack`); undefined when there is no hub or no such fact. */
async function hubReadFact($: EngineInterface, key: string): Promise<Awaited<ReturnType<HubMods['read']>> | undefined> {
  try {
    return (await $.mods.read({ key })) ?? undefined
  } catch {
    return undefined
  }
}

/** Whether the shared panel shows tab `id` now; read while drawing, it subscribes the drawing. */
async function hubTabIs($: EngineInterface, id: string): Promise<boolean> {
  const { value } = await $.state.get({ plugin: 'mods-hub', key: 'tab' })
  return value === id
}
/**
 * Runs a mod's start-up work (the hub hello, a first scan, loading what it keeps) once `session.start` has returned,
 * after a short delay staggered by the mod's name (0.15–1.35 s), so ~200 mods sharing one hooks worker do not all wait
 * on the hub, a process or the disk inside the session.start chain (`ran past its 10s budget`). A failure is logged
 * to the debug log. Call it from `session.start` in place of `await work()`; never await the hub there
 * (scripts/check-startup.mjs).
 */
function afterStart($: EngineInterface, mod: string, work: () => Promise<unknown>): void {
  let hash = 7
  for (let i = 0; i < mod.length; i += 1) hash = (hash * 31 + mod.charCodeAt(i)) % 1_200
  $.clock.after(150 + hash, () => {
    void work().catch(error => $.ui.log(`${mod}: start-up work failed: ${error instanceof Error ? error.message : String(error)}`, { to: 'debug' }))
  })
}
// #endregion @vendored shared/hub-client.ts
