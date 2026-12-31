#!/usr/bin/env node
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const SKILL_NAME = 'auto-draft';
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const ITEMS = ['SKILL.md', 'README.md', 'references', 'scripts'];

const usage = `auto-draft — install or uninstall the document-writing Agent Skill

Usage:
  npx -y github:Momoyeyu/auto-draft [options]

Installs to the standard agent skills directory ~/.agents/skills/auto-draft by default.

Options:
  --dir <path>       Custom skill directory (repeatable; overrides the default), e.g. /path/to/skills/auto-draft
  --uninstall        Remove auto-draft from target directories
  --dry-run          Print planned actions without changing files
  --force            Allow replacing symlinks or non-auto-draft directories
  -h, --help         Show this help
  -v, --version      Print version
`;

function parseArgs(argv) {
  const opts = { dirs: [], uninstall: false, dryRun: false, force: false, help: false, version: false };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a === '-h' || a === '--help') opts.help = true;
    else if (a === '-v' || a === '--version') opts.version = true;
    else if (a === '--uninstall') opts.uninstall = true;
    else if (a === '--dry-run') opts.dryRun = true;
    else if (a === '--force') opts.force = true;
    else if (a === '--dir' || a.startsWith('--dir=')) {
      const v = a.includes('=') ? a.slice(a.indexOf('=') + 1) : argv[++i];
      if (!v) throw new Error('--dir requires a path');
      opts.dirs.push(expandHome(v));
    } else {
      throw new Error(`Unknown argument: ${a}\n\n${usage}`);
    }
  }
  return opts;
}

function expandHome(p) {
  if (p === '~') return os.homedir();
  if (p.startsWith('~/') || p.startsWith('~\\')) return path.join(os.homedir(), p.slice(2));
  return path.resolve(p);
}

function resolveDests(opts) {
  const dirs = opts.dirs.length
    ? opts.dirs
    : [path.join(os.homedir(), '.agents', 'skills', SKILL_NAME)];
  return [...new Set(dirs)];
}

function copyFilter(src) {
  const base = path.basename(src);
  return base !== '__pycache__' && !base.endsWith('.pyc') && base !== '.DS_Store';
}

function inspectDest(dest) {
  let stat;
  try {
    stat = fs.lstatSync(dest);
  } catch (e) {
    if (e.code === 'ENOENT') return 'missing';
    throw e;
  }
  if (stat.isSymbolicLink()) return 'symlink';
  if (!stat.isDirectory()) return 'unknown';
  try {
    const head = fs.readFileSync(path.join(dest, 'SKILL.md'), 'utf8').slice(0, 400);
    return new RegExp(`^name:\\s*["']?${SKILL_NAME}["']?\\s*$`, 'm').test(head) ? 'owned' : 'unknown';
  } catch {
    return 'unknown';
  }
}

function removeDest(dest, kind, opts) {
  if (kind === 'missing') {
    console.log(`Skipped (not installed): ${dest}`);
    return;
  }
  if ((kind === 'symlink' || kind === 'unknown') && !opts.force) {
    throw new Error(`Refusing to remove unmanaged ${kind}: ${dest} (pass --force once verified)`);
  }
  console.log(`${opts.dryRun ? '[dry-run] ' : ''}Remove: ${dest}`);
  if (opts.dryRun) return;
  if (kind === 'symlink') fs.unlinkSync(dest);
  else fs.rmSync(dest, { recursive: true, force: true });
}

function installTo(dest, opts) {
  const kind = inspectDest(dest);
  if ((kind === 'symlink' || kind === 'unknown') && !opts.force) {
    throw new Error(`Refusing to overwrite unmanaged ${kind}: ${dest} (pass --force once verified)`);
  }
  console.log(`${opts.dryRun ? '[dry-run] ' : ''}Install ${SKILL_NAME} v${version()} -> ${dest}${kind === 'missing' ? '' : ' (update)'}`);
  if (opts.dryRun) return;

  const parent = path.dirname(dest);
  fs.mkdirSync(parent, { recursive: true });
  const staging = fs.mkdtempSync(path.join(parent, `.${SKILL_NAME}-staging-`));
  const backup = `${staging}.old`;
  try {
    for (const item of ITEMS) {
      fs.cpSync(path.join(ROOT, item), path.join(staging, item), { recursive: true, filter: copyFilter });
    }
    if (kind === 'symlink') fs.unlinkSync(dest);
    else if (kind !== 'missing') fs.renameSync(dest, backup);
    try {
      fs.renameSync(staging, dest);
    } catch (e) {
      if (fs.existsSync(backup)) fs.renameSync(backup, dest);
      throw e;
    }
  } finally {
    fs.rmSync(staging, { recursive: true, force: true });
    fs.rmSync(backup, { recursive: true, force: true });
  }
}

function version() {
  return JSON.parse(fs.readFileSync(path.join(ROOT, 'package.json'), 'utf8')).version;
}

try {
  const opts = parseArgs(process.argv.slice(2));
  if (opts.help) process.stdout.write(usage);
  else if (opts.version) console.log(version());
  else {
    const dests = resolveDests(opts);
    for (const dest of dests) {
      if (opts.uninstall) removeDest(dest, inspectDest(dest), opts);
      else installTo(dest, opts);
    }
    if (!opts.uninstall && !opts.dryRun) console.log('Done — start a new session to use auto-draft.');
  }
} catch (e) {
  console.error(`Error: ${e.message}`);
  process.exitCode = 1;
}
