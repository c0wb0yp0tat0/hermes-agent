// @vitest-environment jsdom
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'

const notify = vi.hoisted(() => vi.fn())

vi.mock('@/store/notifications', () => ({ dismissNotification: vi.fn(), notify, notifyError: vi.fn() }))
vi.mock('@/store/profile', async original => ({
  ...(await original<Record<string, unknown>>()),
  // The composer effect of a landed activation; the dial itself is out of scope here.
  ensureGatewayAgent: vi.fn(async (connection: string, target: string) => {
    ;(await import('@/store/session')).setComposerSelectionOwner(connection, target)
  })
}))

const KEY = 'hermes.desktop.composer'

function save(scope: string, model: string, source: 'default' | 'manual') {
  window.localStorage.setItem(`${KEY}.model${scope}`, model)
  window.localStorage.setItem(`${KEY}.provider${scope}`, 'p')
  window.localStorage.setItem(`${KEY}.model-source${scope}`, source)
}

/** A new window on this device: every store re-evaluates over the same localStorage. */
async function openWindow(profile = 'default') {
  vi.resetModules()
  const session = await import('@/store/session')
  const gateway = await import('@/store/gateway')
  const profiles = await import('@/store/profile')
  const { desktopSessionCreateParams } = await import('@/app/session/hooks/use-session-actions/session-create-request')
  const descriptor = { baseUrl: '', connectionId: 'local', mode: 'local', profile } as never

  const reconnect = () => {
    gateway.setPrimaryGatewayConnection(descriptor, profile)
    profiles.$activeGatewayProfile.set(profile)
    session.setConnection(descriptor)
  }

  reconnect()

  return {
    newChat: async (target = profile) =>
      (await desktopSessionCreateParams('', { connectionId: 'local', profile: target })).model,
    pick: (model: string) => {
      session.setCurrentModel(model)
      session.setCurrentProvider('p')
      session.markComposerSelectionManual()
    },
    pill: () => session.$currentModel.get(),
    reconnect
  }
}

beforeEach(() => {
  window.localStorage.clear()
  notify.mockClear()
})
afterEach(() => window.localStorage.clear())

describe('one local agent has one saved model pick (#176120)', () => {
  it.each(['default', 'work'])('new chats of "%s" follow the latest pick in every window state', async profile => {
    const first = await openWindow(profile)
    first.pick('old')
    expect(await first.newChat()).toBe('old')
    first.pick('new')

    const second = await openWindow(profile)
    expect(second.pill()).toBe('new')
    expect([await second.newChat(), await second.newChat()]).toEqual(['new', 'new'])

    // A gateway restart republishes the primary descriptor.
    second.reconnect()
    expect([second.pill(), await second.newChat()]).toEqual(['new', 'new'])
    expect(await second.newChat('other')).toBeUndefined()
  })

  // Older builds left the two stores disagreeing. The registry scope is what all but a window's first chat used.
  it.each([
    ['default', 'default', undefined, 'bare'],
    ['default', 'manual', 'registry', 'bare'],
    ['work', 'default', undefined, 'bare'],
    ['default', undefined, 'bare', null]
  ] as const)('on upgrade, "%s" with a %s registry pick sends %s and offers %s back', async (...row) => {
    const [profile, registrySource, sent, offered] = row
    save('', 'bare', 'manual')

    if (registrySource) {
      save(`.registry.local.${profile}`, 'registry', registrySource)
    }

    const window = await openWindow(profile)
    expect([await window.newChat(), await window.newChat()]).toEqual([sent, sent])
    expect(await window.newChat('other')).toBeUndefined()

    // Unanswered, a later window still offers it; taking it back makes it the pick, for good.
    const later = await openWindow(profile)
    const { storedEarlierPick } = await import('@/store/composer-scope')
    expect(storedEarlierPick()?.model ?? null).toBe(offered)

    if (offered) {
      await vi.waitFor(() => expect(notify).toHaveBeenCalled())
      const notice = notify.mock.lastCall![0]
      notice.action.onClick()
      notice.onDismiss()
      expect([await later.newChat(), storedEarlierPick()]).toEqual([offered, null])
    }
  })
})
