export function useStudioMood() {
  const isNight = useState<boolean>('sc-studio-night', () => false)

  function toggleNight() {
    isNight.value = !isNight.value
  }

  return { isNight, toggleNight }
}
