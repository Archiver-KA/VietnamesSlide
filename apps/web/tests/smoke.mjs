// Run only against a fresh loopback database with all migrations applied.
// No test identity, answer key or test auth plugin is imported by a route.
import { billingChecks, selectionChecks } from './billing.mjs'
import { studyChecks } from './study.mjs'
import { test } from 'node:test'
import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { betterAuth } from 'better-auth'
import { testUtils } from 'better-auth/plugins'
import { prismaAdapter } from 'better-auth/adapters/prisma'
import { db } from '@easy-viet/db'
import { isDeepStrictEqual } from 'node:util'
import { InvalidInput } from '@easy-viet/contracts'
import { decode, version } from '../src/server/content.ts'
import { advance } from '@easy-viet/learning-core'

const base = process.env.BETTER_AUTH_URL
const url = new URL(process.env.DATABASE_URL)
assert.equal(url.hostname, '127.0.0.1')
assert.equal(url.pathname, '/ev_b02_test')
assert.equal(url.search, '?schema=easy_viet')
assert.equal(new URL(base).hostname, '127.0.0.1')
assert.equal(process.env.GOOGLE_CLIENT_ID, 'smoke')
const options = {
  baseURL: base,
  secret: process.env.BETTER_AUTH_SECRET,
  database: prismaAdapter(db, { provider: 'postgresql' }),
  account: { fields: { accessTokenExpiresAt: 'expiresAt' } },
  advanced: { useSecureCookies: false },
  plugins: [testUtils()],
  telemetry: { enabled: false },
}
const { test: helpers } = await betterAuth(options).$context

const hanoi = 'node_hn_l1_old_quarter',
  pho = 'node_hn_l2_order_pho'
const load = (id) =>
  JSON.parse(readFileSync(new URL('../../../content/lessons/nodes/' + id + '.json', import.meta.url)))
const lessons = [load(hanoi), load(pho)]
const slides = lessons[0].sessions.flatMap((s) => s.slides)
function toTestRows({ node, sessions }) {
  return sessions
    .flatMap((s) =>
      s.slides.map((t) => ({
        id: node.id + '/' + t.id,
        slideType: t.type,
        maxPoints: 10 * t.maxPoints,
        contentJson: {
          format: 'ev.web.v1',
          planId: s.planId,
          slideId: t.id,
          titleVi: t.titleVi,
          dialogue: t.dialogue,
          interaction: t.interaction ?? null,
        },
      })),
    )
    .map((t, orderIndex) => ({ ...t, orderIndex }))
}
// Disposable rehearsal only. No provider, production importer or publication path.
async function rehearsal() {
  const rows = readFileSync(
    new URL('../../../content/sources/07_Master_Curriculum_Nodes_A1_to_C2.csv', import.meta.url),
    'utf8',
  )
    .trim()
    .split(/\r?\n/)
    .slice(1)
  const batch = []
  const missing = []
  for (const row of rows) {
    const [id, arcId, parent, layer, cefrLevel, releasePhase, accessTier, threshold] = row.split(',', 8)
    if (releasePhase !== 'v1.0') continue
    const source = load(id)
    const { node } = source
    const meta = {
      id,
      arcId,
      parentId: parent || null,
      layer: Number(layer),
      cefrLevel,
      accessTier,
      passThresholdPct: Number(threshold),
    }
    for (const [key, value] of Object.entries(meta)) assert.equal(node[key], value, id + ' ' + key)
    if (node.sceneAssetId == null) missing.push(id)
    else assert.ok(typeof node.sceneAssetId === 'string' && node.sceneAssetId.trim())
    const slides = toTestRows(source)
    batch.push({
      ...meta,
      releasePhase,
      titleVi: node.titleVi,
      titleLocalized: {},
      hotspotsJson: [],
      sceneAssetId: node.sceneAssetId ?? 'test-only-missing-scene',
      isPublished: false,
      maxScore: slides.reduce((n, s) => n + s.maxPoints, 0),
      slides,
    })
  }
  assert.deepEqual(missing.sort(), [
    'node_boss_a1_checkpoint',
    'node_ha_l4_cham_heritage',
    'node_hn_l4_craft_village',
    'node_life_time_schedule',
    'node_pre_alphabet_tones',
    'node_pre_spelling_telex',
  ])
  assert.equal(batch.length, 19)
  const empty = async () => {
    assert.equal(await db.storyArc.count(), 0)
    assert.equal(await db.mapNode.count(), 0)
    assert.equal(await db.lessonSlide.count(), 0)
  }
  async function stage(tx, entries) {
    const versions = []
    for (const { slides, ...meta } of entries) {
      const { id, arcId } = meta
      const steps = decode({ ...meta, slides })
      if (!(await tx.storyArc.findUnique({ where: { id: arcId } }))) {
        await tx.storyArc.create({
          data: { id: arcId, slug: arcId, titleJson: {}, descriptionJson: {}, isPublished: false },
        })
      }
      if (!(await tx.mapNode.findUnique({ where: { id } }))) {
        await tx.mapNode.create({ data: { ...meta, slides: { create: slides } } })
      }
      const stored = await tx.mapNode.findUniqueOrThrow({
        where: { id },
        include: { slides: { orderBy: { orderIndex: 'asc' } } },
      })
      for (const [key, value] of Object.entries(meta))
        assert.deepEqual(stored[key], value, id + ' ' + key)
      const ordered = stored.slides.map(({ nodeId, id: slide, ...fields }, i) => {
        assert.equal(nodeId, id)
        assert.equal(slide, slides[i].id)
        return fields
      })
      if (
        !isDeepStrictEqual(
          ordered,
          slides.map(({ id, ...fields }) => fields),
        )
      ) {
        throw Error('Different projection under existing identity')
      }
      const lesson = {
        id,
        maxScore: stored.maxScore,
        slides: ordered.map(({ orderIndex, slideType, contentJson, maxPoints }) => ({
          orderIndex,
          slideType,
          contentJson,
          maxPoints,
        })),
      }
      const actual = decode(lesson)
      assert.deepEqual(actual, steps)
      for (const { view } of actual) {
        assert.deepEqual(Object.keys(view).sort(), [
          'choices',
          'dialogue',
          'planId',
          'promptVi',
          'slideId',
          'titleVi',
          'type',
        ])
        for (const choice of view.choices) assert.deepEqual(Object.keys(choice).sort(), ['id', 'textVi'])
        for (const line of view.dialogue)
          assert.deepEqual(Object.keys(line).sort(), ['speakerId', 'textVi'])
      }
      versions.push(version(lesson))
    }
    return versions
  }
  const rollback = Error('End of rehearsal')
  await empty()
  await assert.rejects(
    db.$transaction(
      async (tx) => {
        const first = await stage(tx, batch)
        assert.deepEqual(await stage(tx, batch), first)
        assert.equal(await tx.lessonSlide.count(), 1020)
        assert.equal(await tx.mapNode.count({ where: { isPublished: false } }), 19)
        assert.equal(await tx.storyArc.count({ where: { isPublished: true } }), 0)
        await tx.$executeRaw`SET CONSTRAINTS ALL IMMEDIATE`
        throw rollback
      },
      { timeout: 30000 },
    ),
    (err) => err === rollback,
  )
  await empty()
  const corrupt = structuredClone(batch[1])
  corrupt.slides.find((s) => s.maxPoints).contentJson.interaction.correctOptionId = 'bad'
  await assert.rejects(
    db.$transaction((tx) => stage(tx, [batch[0], corrupt])),
    InvalidInput,
  )
  await empty()
  const drift = structuredClone(batch[0])
  drift.slides[0].contentJson.titleVi += ' changed'
  await assert.rejects(
    db.$transaction((tx) => stage(tx, [batch[0], drift])),
    /Different projection/,
  )
  await empty()
}

async function fixtures(t) {
  assert.deepEqual(await db.$queryRaw`SELECT current_database() as name`, [{ name: 'ev_b02_test' }])
  assert.equal(await db.user.count(), 0)
  assert.equal(await db.storyArc.count(), 0)
  await t.test('P0: v1.0 private projection, repeat import, conflict and rollback', rehearsal)
  await db.$transaction(async (tx) => {
    await tx.storyArc.create({
      data: {
        id: lessons[0].node.arcId,
        slug: 'hanoi',
        titleJson: {},
        descriptionJson: {},
        isPublished: true,
      },
    })
    for (const { node, sessions } of lessons) {
      const rows = toTestRows({ node, sessions })
      const {
        id,
        arcId,
        parentId,
        titleVi,
        layer,
        accessTier,
        cefrLevel,
        sceneAssetId,
        passThresholdPct,
      } = node
      await tx.mapNode.create({
        data: {
          id,
          arcId,
          parentId,
          titleVi,
          layer,
          accessTier,
          cefrLevel,
          sceneAssetId,
          passThresholdPct,
          titleLocalized: {},
          hotspotsJson: [],
          releasePhase: 'v1.0',
          isPublished: true,
          maxScore: rows.reduce((sum, t) => sum + t.maxPoints, 0),
          slides: { create: rows },
        },
      })
    }
  })
}
async function login(email) {
  const user = await helpers.saveUser(helpers.createUser({ email, emailVerified: true }))
  const { headers } = await helpers.login({ userId: user.id })
  return headers.get('cookie')
}
let cookie
async function request(path, body, status = 200, as = cookie, origin = base) {
  const response = await fetch(base + '/api/' + path, {
    method: body === undefined ? 'GET' : path === 'v1/profile' ? 'PATCH' : 'POST',
    redirect: 'manual',
    headers: { origin, 'content-type': 'application/json', ...(as ? { cookie: as } : {}) },
    body: body === undefined ? undefined : JSON.stringify(body),
  })
  const data = await response.text()
  assert.equal(response.status, status, path + ' returned ' + response.status)
  if (path === 'v1/attempts' || path === 'v1/catalog') {
    assert.doesNotMatch(data, /"feedback"|"answer"|feedbackVi|correctOrder|correctId|sampleResponseVi/)
  }
  if (path.startsWith('v1/')) {
    assert.match(response.headers.get('cache-control'), /no-store/)
    assert.doesNotMatch(
      data,
      /correctOptionId|answerVi|sampleResponseVi|rubricVi|accessToken|refreshToken|"token"/,
    )
  }
  return data ? JSON.parse(data) : null
}

test('B0/B8: unique source keys, all v1.0 projections and no answer fields', () => {
  const csv = readFileSync(
    new URL('../../../content/sources/07_Master_Curriculum_Nodes_A1_to_C2.csv', import.meta.url),
    'utf8',
  )
  const plans = new Set(),
    ids = new Set()
  let free = 0,
    pro = 0,
    written = 0,
    count = 0
  for (const row of csv.trim().split(/\r?\n/).slice(1)) {
    // The seven leading identifier columns have no quoted delimiters.
    const [id, , , , , phase, tier] = row.split(',', 7)
    const source = load(id)
    assert.equal(source.node.id, id)
    for (const s of source.sessions) {
      plans.add(s.planId)
      for (const slide of s.slides) ids.add(id + '/' + slide.id)
    }
    if (phase !== 'v1.0') continue
    const rows = toTestRows(source)
    const steps = decode({
      id,
      slides: rows,
      maxScore: rows.reduce((total, s) => total + s.maxPoints, 0),
    })
    assert.doesNotMatch(
      JSON.stringify(steps.map((s) => s.view)),
      /answerVi|correctOptionId|rubricVi|feedbackVi/,
    )
    if (tier === 'FREE') free++
    else {
      assert.equal(tier, 'PRO')
      pro++
    }
    for (const [i, step] of steps.entries()) {
      if (!step.view.promptVi || step.view.choices.length) continue
      written++
      assert.equal(step.answer, null)
      assert.equal(step.maxPoints, 0)
      const invalid = structuredClone(rows)
      invalid[i].maxPoints = 10
      assert.throws(() =>
        decode({ id, slides: invalid, maxScore: invalid.reduce((n, s) => n + s.maxPoints, 0) }),
      )
    }
    count += steps.length
  }
  assert.deepEqual([plans.size, ids.size, free, pro, count, written], [583, 3498, 7, 12, 1020, 29])
  const rows = toTestRows(lessons[0])
  rows[0].contentJson.slideId = 'P002-S01'
  assert.throws(() => decode({ id: hanoi, slides: rows, maxScore: 230 }))
})

test('B9: inconsistent keys, ambiguous answers and blank prompts fail closed', () => {
  const rows = structuredClone(toTestRows(lessons[0]))
  const lesson = { id: hanoi, slides: rows, maxScore: rows.reduce((sum, r) => sum + r.maxPoints, 0) }
  const q = rows.find((r) => r.maxPoints).contentJson.interaction
  const before = structuredClone(q)
  q.answerVi = 'Different reference'
  assert.throws(() => decode(lesson))
  Object.assign(q, structuredClone(before))
  q.options.find((o) => o.id !== q.correctOptionId).textVi = ' ' + q.answerVi.normalize('NFD')
  assert.throws(() => decode(lesson))
  Object.assign(q, structuredClone(before))
  q.promptVi = '  '
  assert.throws(() => decode(lesson))
})

test('penalty floor, neutral step and progression', () => {
  let state = { units: 0, cursor: 0, revision: 0, mistakes: 0 }
  for (let i = 0; i < 12; i++) state = advance(state, 10, false)
  assert.deepEqual(advance(state, 10, true), { units: 0, cursor: 1, revision: 13, mistakes: 0 })
  assert.throws(() => advance(state, 10, null))
  assert.equal(advance(state, 0, null).units, 0)
})

test('web authentication, isolation, curriculum and mastery', async (t) => {
  t.after(() => db.$disconnect())
  await fixtures(t)
  await db.vocabItem.create({
    data: {
      id: 'test-word',
      wordVi: 'xin chào',
      ipa: 'fixture',
      tonePattern: 'fixture',
      cefrLevel: 'A1',
      meaningJson: { en: 'hello', ja: 'こんにちは', ko: '안녕하세요', zh: '你好' },
      audioUrl: 'https://example.invalid/',
      introducedInNodeId: hanoi,
    },
  })
  await request('v1/profile', undefined, 401)
  await request('auth/sign-in/social', { provider: 'other' }, 400)
  await request(
    'auth/sign-in/social',
    { provider: 'google', callbackURL: 'https://example.invalid' },
    400,
  )
  const redirect = await request('auth/sign-in/social', { provider: 'google' })
  assert.equal(new URL(redirect.url).hostname, 'accounts.google.com')
  assert.ok(new URL(redirect.url).searchParams.get('state'))
  assert.equal(
    new URL(redirect.url).searchParams.get('redirect_uri'),
    base + '/api/auth/callback/google',
  )
  assert.equal(await db.verification.count(), 1)
  cookie = await login('student@example.invalid')
  const other = await login('second@example.invalid')
  const profile = { nativeLang: 'JA', targetDialect: 'NORTHERN' }
  assert.equal((await request('v1/profile', profile)).nativeLang, 'JA')
  await request('v1/profile', { ...profile, xpTotal: 500 }, 400)
  await request('v1/profile', profile, 403, cookie, 'https://example.invalid')
  await request('v1/profile', { ...profile, targetDialect: 'SOUTHERN' }, 400)
  assert.equal((await request('v1/profile', undefined, 200, other)).nativeLang, 'EN')
  const catalog = async () => (await request('v1/catalog')).nodes
  const nodes = await catalog()
  assert.equal(nodes.length, 2)
  const identity = (nodeId, number = 1) => ({
    nodeId,
    number,
    version: nodes.find((n) => n.id === nodeId).version,
  })
  assert.equal((await request('v1/attempts', identity(pho), 403)).error, 'PARENT_REQUIRED')
  await request('v1/attempts', identity(hanoi, 2), 409)
  await request('v1/attempts', { ...identity(hanoi), version: '0'.repeat(64) }, 409)
  assert.equal(await db.userNodeProgress.count(), 0)
  const open = (number) => request('v1/attempts', identity(hanoi, number))
  const [run, duplicate] = await Promise.all([open(1), open(1)])
  assert.deepEqual(run, duplicate)
  assert.equal(await db.learningAttempt.count(), 1)
  assert.equal(run.step.planId, hanoi + '/P001')
  const first = {
    ...identity(hanoi),
    attemptId: run.attemptId,
    revision: 0,
    slideId: run.step.slideId,
    optionId: null,
  }
  await request('v1/answers', first, 409, other)
  await request('v1/answers', { ...first, slideId: 'P008-S06' }, 409)
  await request('v1/answers', { ...first, units: 230 }, 400)
  await request('v1/answers', { ...first, optionId: 'o1' }, 400)
  await request('v1/answers', { ...first, slideId: 'x'.repeat(400) }, 413)
  await request('v1/answers', { ...first, attemptId: 'c' + '0'.repeat(24) }, 409)
  assert.equal(await db.learningSubmission.count(), 0)
  for (const number of [1, 2]) {
    let revision = 0
    for (const [i, slide] of slides.entries()) {
      const current = await open(number)
      assert.equal(current.revision, revision)
      assert.equal(current.step.slideId, slide.id)
      assert.equal(current.result, null)
      const task = slide.interaction
      const input = { ...identity(hanoi, number), attemptId: current.attemptId, slideId: slide.id }
      const correct = task?.correctOptionId ?? null
      if (slide.maxPoints && (number === 2 || i === 3)) {
        const wrong = { ...input, revision, optionId: task.options.find((o) => o.id !== correct).id }
        const [a, b] = await Promise.all([request('v1/answers', wrong), request('v1/answers', wrong)])
        assert.equal(a.correct, false)
        assert.deepEqual(a, b)
        assert.equal(a.revision, revision + 1)
        await request('v1/answers', { ...wrong, optionId: correct }, 409)
        revision++
      }
      const body = { ...input, revision, optionId: correct }
      const submit = () => request('v1/answers', body)
      const closing = i === slides.length - 1
      const burst = number === 1 && i === 0
      const timings = []
      const responses = await Promise.all(
        Array.from({ length: burst ? 12 : closing ? 2 : 1 }, async () => {
          const start = performance.now()
          const reply = await submit()
          timings.push(Math.round(performance.now() - start))
          return reply
        }),
      )
      const [result, replay] = responses
      if (burst) {
        for (const reply of responses) assert.deepEqual(reply, result)
        assert.equal(await db.learningSubmission.count(), 1)
        timings.sort((a, b) => a - b)
        t.diagnostic(
          'Loopback POST answers, 12 concurrent identical requests, 1 receipt, ms p50=' +
            timings[5] +
            ' p95=' +
            timings[11],
        )
      }
      if (closing) assert.deepEqual(result, replay)
      assert.equal(result.correct, task ? true : null)
      assert.equal(result.revision, ++revision)
      if (i === slides.length - 1) assert.deepEqual(await submit(), result)
    }
    const final = await open(number)
    assert.equal(final.step, null)
    assert.deepEqual(final.result, {
      units: number === 1 ? 229 : 207,
      maxUnits: 230,
      lastScorePct: number === 1 ? 99 : 90,
      lastPassed: true,
      bestScorePct: 99,
      threshold: 75,
      isPassed: true,
    })
    assert.equal((await db.userNodeProgress.findFirst()).attempts, number)
  }
  assert.equal(await db.learningSubmission.count(), 120)
  assert.equal((await request('v1/attempts', identity(pho), 403)).error, 'PRO_REQUIRED')
  assert.equal(await db.userNodeProgress.count(), 1)
  const foreign = await request('v1/attempts', identity(hanoi), 200, other)
  assert.notEqual(foreign.attemptId, run.attemptId)
  await request('v1/answers', first, 409, other)
  assert.equal((await request('v1/attempts', identity(hanoi), 200, other)).revision, 0)
  await t.test('B9: conflicting answers at the same revision commit exactly one receipt', async () => {
    const send = (body) => request('v1/answers', body, 200, other)
    const identity2 = { ...first, attemptId: foreign.attemptId }
    await send(identity2)
    const step = (await request('v1/attempts', identity(hanoi), 200, other)).step
    const choices = step.choices.slice(0, 2)
    assert.equal(choices.length, 2)
    const replies = await Promise.all(
      choices.map(async (c) => {
        const body = { ...identity2, slideId: step.slideId, revision: 1, optionId: c.id }
        const result = await fetch(base + '/api/v1/answers', {
          method: 'POST',
          headers: { origin: base, cookie: other, 'content-type': 'application/json' },
          body: JSON.stringify(body),
        })
        return { body, status: result.status, data: await result.json() }
      }),
    )
    assert.deepEqual(replies.map((r) => r.status).sort(), [200, 409])
    assert.equal(replies.find((r) => r.status === 409).data.error, 'REVISION_CONFLICT')
    const accepted = replies.find((r) => r.status === 200)
    assert.deepEqual(await send(accepted.body), accepted.data)
    const after = await db.learningAttempt.findUniqueOrThrow({ where: { id: foreign.attemptId } })
    assert.equal(after.revision, 2)
    assert.equal(after.cursor, accepted.data.correct ? 2 : 1)
    assert.equal(after.mistakes, accepted.data.correct ? 0 : 1)
    assert.equal(await db.learningSubmission.count({ where: { attemptId: foreign.attemptId } }), 2)
  })
  await t.test('B3 bookmarks, calendar, owner checks and duplicate FSRS reviews', () =>
    studyChecks(request, other, hanoi),
  )
  if (process.env.EV_BROWSER_SMOKE === '1') {
    const { browserJourney } = await import('./browser.mjs')
    await t.test('B5–B8 browser, simulated Google callback, full lesson and review', () =>
      browserJourney(...lessons),
    )
  }
  await t.test('B4 selection, half-open periods and reset boundaries', selectionChecks)
  await t.test('B4 signed local events, last slot race, arc and refund', () =>
    billingChecks(request, other, cookie, pho),
  )
  await db.storyArc.updateMany({ data: { isPublished: false } })
  assert.equal((await catalog()).length, 0)
  await request('v1/attempts', identity(hanoi), 404)
  await request('v1/answers', first, 404)
  await request('v1/saved', { nodeId: hanoi, saved: true }, 404)
  assert.deepEqual((await request('v1/catalog', undefined, 200, other)).nodes, [])
  await db.session.updateMany({
    where: { userId: (await request('v1/profile', undefined, 200, other)).id },
    data: { expiresAt: new Date(0) },
  })
  await request('v1/profile', undefined, 401, other)
  await request('v1/answers', { ...first, attemptId: foreign.attemptId }, 401, other)
  assert.equal(await db.learningSubmission.count({ where: { attemptId: foreign.attemptId } }), 2)
  await request('auth/sign-out', {})
  await request('v1/profile', undefined, 401)
})
