import test from 'node:test'
import assert from 'node:assert/strict'
import { clusterPositions, midpoint } from './layout.js'

test('one shared film goes at the center of the seed group', () => {
  const { x, y } = midpoint([{ x: -30, y: 0 }, { x: 50, y: 40 }])
  assert.deepEqual(clusterPositions(x, y, 1), [{ x: 10, y: 20 }])
})

test('multiple films occupy distinct positions around the group center', () => {
  const points = clusterPositions(10, 20, 4, 50)
  assert.deepEqual(points.map(({ x, y }) => [Math.round(x), Math.round(y)]),
    [[10, -30], [60, 20], [10, 70], [-40, 20]])
  assert.deepEqual(clusterPositions(10, 20, 0), [])
})
