import { translateNow } from '@/i18n'
import { persistString } from '@/lib/storage'

import {
  COMPOSER_MODEL_KEY,
  COMPOSER_MODEL_SOURCE_KEY,
  COMPOSER_PROVIDER_KEY,
  composerStorageScope,
  type EarlierPick,
  forgetEarlierPick,
  storedEarlierPick
} from './composer-scope'
import { notify } from './notifications'
import {
  $activeSessionId,
  getComposerSelectionScope,
  markComposerSelectionManual,
  setCurrentModel,
  setCurrentProvider
} from './session'

function restoreEarlierPick({ model, provider, scope }: EarlierPick): void {
  const saved = composerStorageScope(scope)
  const current = getComposerSelectionScope()

  // An open chat's pill shows that chat's model, so only a new-chat composer repaints.
  if (current !== null && composerStorageScope(current) === saved && !$activeSessionId.get()) {
    setCurrentModel(model)
    setCurrentProvider(provider)
    markComposerSelectionManual()

    return
  }

  persistString(`${COMPOSER_MODEL_KEY}${saved}`, model)
  persistString(`${COMPOSER_PROVIDER_KEY}${saved}`, provider)
  persistString(`${COMPOSER_MODEL_SOURCE_KEY}${saved}`, 'manual')
}

/** An upgrade that set a saved pick aside says so, at every start until the user answers. */
export function offerEarlierPick(): void {
  const pick = storedEarlierPick()

  if (!pick) {
    return
  }

  notify({
    action: { label: translateNow('desktop.useEarlierPick'), onClick: () => restoreEarlierPick(pick) },
    durationMs: 0,
    id: 'earlier-model-pick',
    message: translateNow('desktop.earlierPickUnused', pick.model),
    onDismiss: forgetEarlierPick,
    persistent: true
  })
}
