// A small lock for lab 5: promptfoo may only connect to Ollama and to this computer.
//
// run-tests.mjs loads this file before promptfoo starts. Why it is here: promptfoo 0.128.0
// sends one short message to its makers even when usage statistics are switched off.
import { appendFileSync } from 'node:fs';
import net from 'node:net';

const ollama = new URL(process.env.NORA_OLLAMA || 'http://127.0.0.1:11434').hostname;
const allowed = new Set(['localhost', '127.0.0.1', '::1', ollama]);
const connect = net.Socket.prototype.connect;

net.Socket.prototype.connect = function (...args) {
  const first = Array.isArray(args[0]) ? args[0][0] : args[0];
  const host = typeof first === 'object' && first !== null ? first.host : typeof args[1] === 'string' ? args[1] : undefined;
  if (host === undefined || allowed.has(host)) return connect.apply(this, args);
  if (process.env.NORA_BLOCKED) appendFileSync(process.env.NORA_BLOCKED, host + '\n');
  process.nextTick(() => this.destroy(new Error('Blocked by the lab: ' + host)));
  return this;
};
