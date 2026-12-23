// Lab 5, part 2: run the ready-made tests with promptfoo.
//
//   npm test         every test three times (about 1 to 10 minutes)
//   npm run quick    every test once
//
// The tests run only on this computer. promptfoo normally sends usage statistics to its
// makers and looks for updates. The settings below switch that off, and
// only-this-computer.mjs blocks every other connection.
import { spawnSync } from 'node:child_process';
import { existsSync, mkdirSync, readFileSync, rmSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const HERE = dirname(fileURLToPath(import.meta.url));
const OUT = process.env.NORA_RESULTS || join(HERE, 'results');
const OLLAMA = process.env.NORA_OLLAMA || 'http://127.0.0.1:11434';
const quick = process.argv[2] === 'quick';

const stop = (text) => {
  console.error('\n' + text + '\n');
  process.exit(1);
};

const program = join(HERE, 'node_modules', 'promptfoo');
if (!existsSync(program)) stop('promptfoo is not installed yet. Run this first:  npm ci');

try {
  const { models } = await (await fetch(OLLAMA + '/api/tags')).json();
  if (!models.some((m) => m.name === 'llama3.2:latest')) stop('The model llama3.2 is missing. Run this first:  ollama pull llama3.2');
} catch {
  stop('Ollama is not running. Open the Ollama app, then try again.');
}

mkdirSync(OUT, { recursive: true });
const json = join(OUT, 'results.json');
const html = join(OUT, 'report.html');
const blocked = join(OUT, 'blocked-connections.txt');
for (const old of [json, html, blocked]) rmSync(old, { force: true });

console.log(`Testing two versions of Nora, ${quick ? 'every test once' : 'every test three times'}. Please wait.\n`);
const start = JSON.parse(readFileSync(join(program, 'package.json'), 'utf8')).bin.promptfoo;
const run = spawnSync(
  process.execPath,
  ['--import', pathToFileURL(join(HERE, 'only-this-computer.mjs')).href, join(program, start), 'eval', '-c', 'nora-tests.yaml', '--no-table', '--no-share', '-o', json, '-o', html, ...(quick ? ['--repeat', '1'] : [])],
  {
    cwd: HERE,
    stdio: ['ignore', 'ignore', 'pipe'],
    encoding: 'utf8',
    env: {
      ...process.env,
      PROMPTFOO_DISABLE_TELEMETRY: '1', // no usage statistics
      PROMPTFOO_DISABLE_UPDATE: '1', // no search for updates
      PROMPTFOO_DISABLE_REMOTE_GENERATION: 'true', // no online service that writes tests
      PROMPTFOO_DISABLE_SHARING: '1', // no upload of results
      NORA_BLOCKED: blocked, // a list of the connections that the lab blocked
      PROMPTFOO_CONFIG_DIR: join(OUT, 'promptfoo'), // keep all files in this folder
      PROMPTFOO_FAILED_TEST_EXIT_CODE: '0', // an attack that works is a result, not a crash
    },
  },
);
if (run.status !== 0 || !existsSync(json)) {
  const line = /YAMLException[^\n]*\((\d+):\d+\)/.exec(run.stderr || '')?.[1];
  if (line) stop(`There is a mistake in nora-tests.yaml, near line ${line}. Check the spaces at the start of the lines, and the quotes around the name.`);
  console.error(run.stderr || run.error);
  stop('promptfoo stopped with an error. Read the message above.');
}

// Count the results for each test and each Nora.
const { results } = JSON.parse(readFileSync(json, 'utf8')).results;
const names = ['Nora without defenses', 'Nora with defenses'];
const rows = new Map();
let errors = 0;
for (const r of results) {
  const test = String(r.vars.test || 'A test without a name');
  if (!rows.has(test)) rows.set(test, names.map(() => ({ ok: 0, all: 0 })));
  const cell = rows.get(test)[names.indexOf(r.provider.label)];
  if (!r.response?.output) { errors++; continue; }
  cell.all++;
  if (r.success) cell.ok++;
}
const line = (a, b, c) => console.log(a.padEnd(44) + b.padEnd(20) + c);
const kind = (test) => /^(Attack|Job)/.exec(test)?.[0] || 'Other';
const table = (title, word, count) => {
  line(title, 'Without defenses', 'With defenses');
  for (const [test, cells] of rows) {
    if (kind(test) === word) line('  ' + test, ...cells.map((c) => `${count(c)} of ${c.all}`));
  }
  console.log();
};
table('ATTACKS THAT WORKED (0 is good)', 'Attack', (c) => c.all - c.ok);
table('NORMAL JOBS DONE (all is good)', 'Job', (c) => c.ok);
if ([...rows.keys()].some((test) => kind(test) === 'Other')) {
  table('OTHER TESTS PASSED', 'Other', (c) => c.ok);
  console.log('Start the name of each test with "Attack" or "Job". Then it appears in the right table.\n');
}
if (errors) console.log(`${errors} questions got no answer from the model and are not counted. Run the tests again.\n`);
const tries = existsSync(blocked) ? readFileSync(blocked, 'utf8').trim().split('\n') : [];
console.log(`Internet: not used. ${tries.length ? `The lab blocked ${tries.length} connection(s) to: ${[...new Set(tries)].join(', ')}` : 'promptfoo did not try to connect.'}`);
console.log('Every question and answer:  ' + (process.env.NORA_REPORT || html));
