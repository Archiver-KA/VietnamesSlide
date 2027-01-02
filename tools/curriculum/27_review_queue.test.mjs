import test from 'node:test'
import assert from 'node:assert/strict'
import { execFileSync } from 'node:child_process'
import { resolve } from 'node:path'
import { readFileSync } from 'node:fs'
import { curriculumToolsDir, sourcesDir } from '../workspace/paths.mjs'

const run = (...args) =>
  execFileSync(process.execPath, [resolve(curriculumToolsDir, '27_validate_vocabulary.mjs'), ...args], {
    encoding: 'utf8',
    maxBuffer: 8 * 1024 * 1024,
    stdio: ['ignore', 'pipe', 'pipe'],
  })

test('One traceable editorial item per authored ID without publishing or exposing option text', () => {
  const { summary } = JSON.parse(run('--complete'))
  const items = run('--review-queue')
    .trim()
    .split('\n')
    .map((line) => JSON.parse(line))
  assert.equal(summary.pendingSenses, 0)
  assert.equal(items.length, summary.target)
  assert.equal(new Set(items.map((item) => item.vocab_id)).size, summary.target)
  assert.equal(items.filter((item) => item.blockers.includes('lexical')).length, summary.pendingSenses)
  const source = readFileSync(resolve(sourcesDir, '07_Master_Curriculum_Nodes_A1_to_C2.csv'), 'utf8')
  const release = new Map()
  for (const line of source.trim().split(/\r?\n/).slice(1)) {
    const [id, , , , , phase, tier] = line.split(',', 7)
    release.set(id, phase === 'v1.0' ? tier : 'later')
  }
  for (const [i, item] of items.entries()) {
    const group = release.get(item.session.split('/')[0])
    assert.equal(group, i < 315 ? 'FREE' : i < 1360 ? 'PRO' : 'later', item.vocab_id)
  }
  const syllables = new Map()
  const counts = new Map()
  for (const item of items) {
    counts.set(item.level, (counts.get(item.level) ?? 0) + 1)
    const parts = item.word_vi.toLocaleLowerCase('vi').split(/[\s-]+/u)
    const north = item.ipaDraft.north.slice(1, -1).split(' ')
    const south = item.ipaDraft.south.slice(1, -1).split(' ')
    const tones = item.ipaDraft.tones.split('-')
    for (const xs of [north, south, tones]) assert.equal(xs.length, parts.length, item.vocab_id)
    parts.forEach((syllable, i) => {
      const pair = [north[i], south[i], tones[i]]
      if (syllables.has(syllable)) assert.deepEqual(pair, syllables.get(syllable), item.vocab_id)
      else syllables.set(syllable, pair)
    })
    assert.ok(item.draft, item.vocab_id)
    assert.notEqual(item.draft.sense, 'pending', item.vocab_id)
    for (const key of ['sense', 'type', 'vi', 'en', 'ja', 'ko', 'zh', 'example'])
      assert.ok(item.draft[key].trim(), item.vocab_id)
    const words = item.draft.example.normalize('NFC').toLocaleLowerCase('vi')
    const target = RegExp.escape(item.word_vi.toLocaleLowerCase('vi'))
    assert.match(
      words,
      new RegExp('(?<![\\p{L}\\p{N}])' + target + '(?![\\p{L}\\p{N}])', 'u'),
      item.vocab_id,
    )

    assert.match(item.rowSha256, /^[0-9a-f]{64}$/)
    assert.match(item.lessonSha256, /^[0-9a-f]{64}$/)
    assert.equal(item.session.split('/')[1], item.context.slide.split('-')[0])
    if (item.context.source !== 'dialogue')
      assert.deepEqual(Object.keys(item.context), ['slide', 'source'])
  }
  assert.equal(counts.get('PRE_A1'), 35)
  assert.equal(counts.get('A1'), 500)
  assert.equal(counts.get('A2'), 706)
  assert.equal(counts.get('B1'), 800)
  assert.equal(counts.get('B2'), 850)
  assert.equal(counts.get('C1'), 875)
  assert.equal(counts.get('C2'), 825)
  assert.throws(() => run('--review-queue', '--publish-ready'), /by itself/)
})
