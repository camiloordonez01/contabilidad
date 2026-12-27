const assert = require('node:assert/strict');
const { readFileSync } = require('node:fs');
const { resolve } = require('node:path');
const { test } = require('node:test');

const featureDirectory = resolve(
  __dirname,
  '../../../specs/001-gestionar-terceros',
);

test('keeps the feature plan and task paths aligned with the module convention', () => {
  const plan = readFileSync(resolve(featureDirectory, 'plan.md'), 'utf8');
  const tasks = readFileSync(resolve(featureDirectory, 'tasks.md'), 'utf8');

  assert.ok(plan.includes('modules/third-parties'));
  assert.ok(
    tasks.includes('backend/src/contexts/third-parties/modules/third-parties/'),
  );
  assert.ok(
    !tasks.includes(
      'backend/src/contexts/third-parties/{contracts,domain,application,infrastructure}',
    ),
  );
});
