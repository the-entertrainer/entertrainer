import { SNAKE_BODY_PATH } from '~/utils/brandMark'

/**
 * Midline of the two edges of the brand snake outline, ordered tail to head,
 * in the mark's own 240x240 coordinates.
 */
export function brandCentreline(): Array<[number, number]> {
  const nums = (SNAKE_BODY_PATH.match(/-?\d+(\.\d+)?/g) ?? []).map(Number)
  const pts: Array<[number, number]> = []
  for (let i = 0; i + 1 < nums.length; i += 2) pts.push([nums[i]!, nums[i + 1]!])
  // The outline runs out along one edge to the tail tip (lowest point), then back.
  let tip = 0
  for (let i = 1; i < pts.length; i++) if (pts[i]![1] > pts[tip]![1]) tip = i
  const edgeA = pts.slice(0, tip + 1)
  const edgeB = pts.slice(tip + 1)
  const mid = edgeA.map(([ax, ay]) => {
    let best = Infinity
    let bx = ax
    let by = ay
    for (let i = 0; i + 1 < edgeB.length; i++) {
      const [px, py] = edgeB[i]!
      const [qx, qy] = edgeB[i + 1]!
      const dx = qx - px
      const dy = qy - py
      const k = Math.min(1, Math.max(0, ((ax - px) * dx + (ay - py) * dy) / (dx * dx + dy * dy || 1)))
      const cx = px + dx * k
      const cy = py + dy * k
      const d = (ax - cx) ** 2 + (ay - cy) ** 2
      if (d < best) { best = d; bx = cx; by = cy }
    }
    return [(ax + bx) / 2, (ay + by) / 2] as [number, number]
  })
  for (let pass = 0; pass < 6; pass++) {
    for (let i = 1; i < mid.length - 1; i++) {
      mid[i] = [
        (mid[i - 1]![0] + mid[i]![0] * 2 + mid[i + 1]![0]) / 4,
        (mid[i - 1]![1] + mid[i]![1] * 2 + mid[i + 1]![1]) / 4
      ]
    }
  }
  const spine = mid.reverse()
  // Head end: carry on past the crossbar toward the left.
  const [hx, hy] = spine[spine.length - 1]!
  spine.push([hx - 9, hy], [hx - 19, hy + 1.4])
  return spine
}
