// Offline source checks, independent of release eligibility and the web projection.
import { test } from 'node:test'
import assert from 'node:assert/strict'
import { readFileSync, readdirSync } from 'node:fs'
import { resolve } from 'node:path'
import { nodesDir, sourcesDir } from '../workspace/paths.mjs'

const rows = readFileSync(resolve(sourcesDir, '07_Master_Curriculum_Nodes_A1_to_C2.csv'), 'utf8')
  .trim()
  .split(/\r?\n/)
  .slice(1)
  .map((line) => {
    // The eight leading identifiers and numeric fields contain no quoted delimiters.
    const [id, arcId, parent, layer, cefrLevel, phase, accessTier, threshold] = line.split(',', 8)
    return {
      id,
      arcId,
      parentId: parent || null,
      layer: Number(layer),
      cefrLevel,
      phase,
      accessTier,
      passThresholdPct: Number(threshold),
    }
  })
const lessons = rows.map(({ id }) => JSON.parse(readFileSync(resolve(nodesDir, id + '.json'), 'utf8')))

function checkParents(items) {
  const byId = new Map(items.map((r) => [r.id, r]))
  assert.equal(byId.size, items.length)
  for (const start of items) {
    const seen = new Set([start.id])
    let node = start
    while (node.parentId) {
      const parent = byId.get(node.parentId)
      assert.ok(parent, 'Missing parent for ' + node.id)
      assert.ok(!seen.has(parent.id), 'Cycle at ' + parent.id)
      if (node.phase === 'v1.0')
        assert.equal(parent.phase, 'v1.0', 'Missing v1.0 prerequisite for ' + node.id)
      seen.add(parent.id)
      node = parent
    }
  }
}

test('B13: every parent chain terminates and v1.0 prerequisites stay in the release', () => {
  assert.equal(rows.length, 51)
  checkParents(rows)
  assert.deepEqual(
    readdirSync(nodesDir)
      .filter((f) => f.endsWith('.json'))
      .sort(),
    rows.map((r) => r.id + '.json').sort(),
  )
  for (const [i, { phase, ...expected }] of rows.entries()) {
    const { node } = lessons[i]
    for (const [key, value] of Object.entries(expected))
      assert.equal(node[key], value, node.id + ' ' + key)
  }
  const root = { id: 'root', phase: 'v1.0' }
  const child = { ...root, id: 'child', parentId: root.id }
  assert.throws(() => checkParents([child]), /Missing parent/)
  assert.throws(() => checkParents([{ ...root, parentId: 'child' }, child]), /Cycle/)
  assert.throws(() => checkParents([{ ...root, phase: 'v2.0' }, child]), /prerequisite/)
})

test('B13: unique introductions and step keys, unambiguous answers, unscored writing', (t) => {
  const plans = new Set(),
    slides = new Set(),
    words = new Set()
  const repeated = []
  let mcq = 0,
    writing = 0,
    scored = 0
  const label = (text) => text.normalize('NFC').trim().replace(/\s+/gu, ' ')
  for (const { node, sessions } of lessons) {
    let max = 0
    for (const [i, s] of sessions.entries()) {
      const prefix = 'P' + String(i + 1).padStart(3, '0')
      assert.equal(s.planId, node.id + '/' + prefix)
      assert.equal(plans.has(s.planId), false)
      plans.add(s.planId)
      for (const word of s.newVocabIds) {
        assert.equal(words.has(word), false, word)
        words.add(word)
      }
      assert.equal(s.slides.length, 6)
      for (const [j, slide] of s.slides.entries()) {
        const key = node.id + '/' + slide.id
        assert.equal(slide.id, prefix + '-S0' + (j + 1), key)
        assert.equal(slides.has(key), false, key)
        slides.add(key)
        assert.ok([0, 1].includes(slide.maxPoints), key)
        const q = slide.interaction
        if (!q?.options) {
          assert.equal(slide.maxPoints, 0, key)
          if (q) {
            writing++
            assert.equal(slide.type, 'SentenceBuilderSlide', key)
            assert.ok(q.answerVi || q.rubricVi, key)
            assert.equal(q.correctOptionId, undefined, key)
          }
          continue
        }
        mcq++
        if (slide.maxPoints) scored++
        max += slide.maxPoints
        const correct = q.options.find((o) => o.id === q.correctOptionId)
        assert.ok(correct, key)
        assert.equal(new Set(q.options.map((o) => o.id)).size, q.options.length, key)
        assert.equal(label(correct.textVi), label(q.answerVi), key)
        const labels = q.options.map((o) => label(o.textVi))
        assert.equal(labels.filter((v) => v === label(q.answerVi)).length, 1, key)
        if (new Set(labels).size !== labels.length) repeated.push(key)
      }
    }
    assert.ok(max > 0, node.id)
  }
  assert.deepEqual([plans.size, slides.size, words.size], [583, 3498, 4591])
  t.diagnostic(JSON.stringify({ mcq, scored, writing, duplicateDistractors: repeated }))
  // This review-bound file remains byte-identical until a replacement is approved.
  // A corrected item automatically drops off the list. Any *new* duplicate fails.
  for (const id of repeated) assert.equal(id, 'node_hn_l3_local_market/P002-S04')
})
