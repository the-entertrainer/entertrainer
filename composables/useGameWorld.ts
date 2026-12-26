export type GamePose = 'idle' | 'blink' | 'hop' | 'wave'

export interface GameDialogue {
  speaker: string
  text: string
  actionLabel?: string
  actionTo?: string
}

export function useGameWorld() {
  const { isNight, toggleNight } = useStudioMood()
  const dialogue = useState<GameDialogue | null>('gw-dialogue', () => null)
  const mapOpen = useState<boolean>('gw-map-open', () => false)
  const visitedRooms = useState<string[]>('gw-visited', () => ['/'])
  const playerPose = useState<GamePose>('gw-pose', () => 'idle')

  function markVisited(path: string) {
    const clean = path.split('#')[0] || '/'
    if (!visitedRooms.value.includes(clean)) {
      visitedRooms.value = [...visitedRooms.value, clean]
    }
  }

  let dialogueTimer: ReturnType<typeof setTimeout> | undefined
  function say(speaker: string, text: string, options?: { actionLabel?: string; actionTo?: string; autoHideMs?: number }) {
    dialogue.value = {
      speaker,
      text,
      actionLabel: options?.actionLabel,
      actionTo: options?.actionTo
    }
    if (import.meta.client && dialogueTimer) clearTimeout(dialogueTimer)
    const ms = options?.autoHideMs ?? 4800
    if (import.meta.client && ms > 0) {
      dialogueTimer = setTimeout(() => {
        if (dialogue.value?.text === text) dialogue.value = null
      }, ms)
    }
  }

  function clearDialogue() {
    if (import.meta.client && dialogueTimer) clearTimeout(dialogueTimer)
    dialogue.value = null
  }

  return {
    isNight,
    toggleNight,
    dialogue,
    mapOpen,
    visitedRooms,
    playerPose,
    markVisited,
    say,
    clearDialogue
  }
}
