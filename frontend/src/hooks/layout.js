const NODE_SPREAD = 160
const INTERSECT_SPREAD = 130

export function radialPositions(cx, cy, n, radius = NODE_SPREAD) {
  return Array.from({ length: n }, (_, i) => {
    const angle = (i / n) * 2 * Math.PI - Math.PI / 2
    return { x: cx + radius * Math.cos(angle), y: cy + radius * Math.sin(angle) }
  })
}

export function clusterPositions(cx, cy, n, radius = INTERSECT_SPREAD) {
  if (n === 1) return [{ x: cx, y: cy }]
  return radialPositions(cx, cy, n, radius)
}

export function midpoint(nodes) {
  if (!nodes.length) return { x: 0, y: 0 }
  return {
    x: nodes.reduce((s, n) => s + (n.x || 0), 0) / nodes.length,
    y: nodes.reduce((s, n) => s + (n.y || 0), 0) / nodes.length,
  }
}
