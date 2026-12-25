import { LOCAL_CONNECTION_ID } from '@hermes/shared'

import type { HermesConnection } from '@/global'
import { connectionScopeSuffix } from '@/lib/connection-scoped'
import { persistString, storedString } from '@/lib/storage'

// The composer's model/effort/fast is sticky UI state, NOT the profile default
// (that lives in Settings → Model). Persisting it in localStorage makes a pick
// follow across Cmd+N and app restarts instead of snapping back to the default.
// Model/provider/source are scoped to the (connection, profile) owner so a
// provider authenticated on one profile cannot contaminate another profile's
// session.create.
export const COMPOSER_MODEL_KEY = 'hermes.desktop.composer.model'
export const COMPOSER_PROVIDER_KEY = 'hermes.desktop.composer.provider'
export const COMPOSER_MODEL_SOURCE_KEY = 'hermes.desktop.composer.model-source'
const LOCAL_PICK_MERGED_KEY = 'hermes.desktop.composer.local-pick-merged'

/** The composer scope of the (connection, profile) owner. */
export const composerScopeForOwner = (connectionId: string, profile: string): string =>
  `.registry.${encodeURIComponent(connectionId)}.${encodeURIComponent(profile.trim() || 'default')}`

const LOCAL_DEFAULT_SCOPE = composerScopeForOwner(LOCAL_CONNECTION_ID, 'default')

/** The storage suffix of a scope. This device's default profile is '' until its first agent activation and
 *  its registry scope after it: one owner, so one set of keys, the historical bare ones (#176120). */
export const composerStorageScope = (scope: string): string =>
  scope === LOCAL_DEFAULT_SCOPE && storedString(LOCAL_PICK_MERGED_KEY) !== null ? '' : scope

export function composerScopeForConnection(connection: HermesConnection | null): string | null {
  if (!connection) {
    return null
  }

  // Electron may infer the sole `local` registry id onto the ordinary primary
  // descriptor. That remains the legacy single-backend path, except for a named
  // profile: the bare keys belong to the default one.
  if (connection.mode !== 'remote' && !connection.registryScoped && (connection.profile || 'default') === 'default') {
    return ''
  }

  if (connection.connectionId) {
    return composerScopeForOwner(connection.connectionId, connection.profile || 'default')
  }

  return connectionScopeSuffix(connection)
}

export const storedComposerString = (base: string, scope: string | null): string | null =>
  scope === null ? null : storedString(`${base}${composerStorageScope(scope)}`)

export interface EarlierPick {
  model: string
  provider: string
  scope: string
}

/** The pick the fold below set aside, until the user answers the notice about it. */
export function storedEarlierPick(): EarlierPick | null {
  try {
    const pick = JSON.parse(storedString(LOCAL_PICK_MERGED_KEY) ?? 'null') as EarlierPick | null

    return pick?.model ? pick : null
  } catch {
    return null
  }
}

export const forgetEarlierPick = (): void => persistString(LOCAL_PICK_MERGED_KEY, '{}')

/** Older builds saved one local owner's pick under both the bare keys and its registry scope. Fold them once, at
 *  the first local descriptor that names its profile; true when that ran, so the caller repaints. The registry
 *  scope is what every chat but a window's first used, so it wins, and a different bare pick is set aside. */
export function mergeLegacyLocalPick(connection: HermesConnection | null): boolean {
  if (
    connection?.connectionId !== LOCAL_CONNECTION_ID ||
    !connection.profile ||
    storedString(LOCAL_PICK_MERGED_KEY) !== null
  ) {
    return false
  }

  const keys = [COMPOSER_MODEL_KEY, COMPOSER_PROVIDER_KEY, COMPOSER_MODEL_SOURCE_KEY]
  const read = (scope: string) => keys.map(key => storedString(`${key}${scope}`))
  const write = (scope: string, values: (null | string)[]) =>
    keys.forEach((key, i) => persistString(`${key}${scope}`, values[i]))

  // The bare keys were the launch profile's; a registry-scoped window does not know which one that is.
  const owner = connection.registryScoped
    ? LOCAL_DEFAULT_SCOPE
    : composerScopeForOwner(LOCAL_CONNECTION_ID, connection.profile)

  const bare = read('')
  const later = read(owner)
  const [model, provider, source] = bare
  const setAside = later[2] && source === 'manual' && (model !== later[0] || provider !== later[1])

  write(owner, later[2] ? later : bare)
  write('', read(LOCAL_DEFAULT_SCOPE))
  write(LOCAL_DEFAULT_SCOPE, [null, null, null])
  persistString(LOCAL_PICK_MERGED_KEY, JSON.stringify(setAside ? { model, provider: provider ?? '', scope: owner } : {}))

  return true
}
