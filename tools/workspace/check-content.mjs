import { execFileSync } from 'node:child_process';
import { resolve } from 'node:path';
import { curriculumToolsDir, repoRoot } from './paths.mjs';

function report(script) {
  const output = execFileSync(process.execPath, [resolve(curriculumToolsDir, script)], {
    cwd: repoRoot,
    encoding: 'utf8',
  });
  return JSON.parse(output);
}

const coverage = report('30_curriculum_coverage.mjs');
const exposure = report('32_audit_vocab_exposure.mjs');
const { totals, nodes, validators } = coverage;
const failures = [];
if (totals.nodes !== 51 || totals.authored.nodes !== totals.nodes) failures.push('authored node count');
for (const key of ['sessions', 'slides', 'new_vocabulary']) {
  if (totals.authored[key] !== totals.planned[key]) failures.push(`${key} coverage`);
}
if (totals.current_pedagogy_approvals !== totals.nodes) failures.push('pedagogy review hashes');
if (totals.stale_pedagogy_approvals || totals.pending_reapproval) failures.push('stale reviews');
if (totals.source_mismatch_nodes || totals.option_balance_needed) failures.push('source or option alignment');
if (!validators.vocabulary.ok || nodes.some(node => !node.validator?.ok)) failures.push('curriculum validators');
if (exposure.totals.missing_in_dialogue_or_interaction || exposure.totals.missing_in_any_slide_text) failures.push('new vocabulary exposure');

console.log(JSON.stringify({
  ok: failures.length === 0,
  nodes: totals.authored.nodes,
  sessions: totals.authored.sessions,
  slides: totals.authored.slides,
  new_vocabulary: totals.authored.new_vocabulary,
  current_pedagogy_approvals: totals.current_pedagogy_approvals,
  failures,
}, null, 2));
if (failures.length) process.exitCode = 1;
