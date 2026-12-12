import { existsSync, mkdirSync, mkdtempSync, readFileSync, writeFileSync } from 'node:fs'
import { join, resolve } from 'node:path'

import { parse } from 'vue/compiler-sfc'

import {
  classifySource,
  discoverApplicationFiles,
  discoverApplicationPaths,
  selectApplicationFiles,
} from '../../../codebase-integrity/commun/application-scope'
import { findDuplicates } from '../../../codebase-integrity/domaines/qualite-code/scripts/verify-duplicates'
import {
  applyExceptions,
  type DebuggerException,
} from '../../../codebase-integrity/domaines/qualite-code/scripts/verify-functions-debug'

import { isDuplicationMode, type DuplicationMode, webappRoot } from './run'

export function evaluateSourceQuality(
  sources: Record<string, string>,
  comparison: Record<string, string>,
  mode: 'functions-debug' | 'duplicates',
  exceptions: DebuggerException[],
  today: string,
) {
  if (mode === 'functions-debug') return applyExceptions(sources, exceptions, today)
  return {
    findings: findDuplicates({ ...sources, ...comparison }, new Set(Object.keys(sources))),
    blocking: [],
  }
}

const duplicationRoots = ['base', 'server', 'services', 'shared', 'dashboard', 'sites']

function duplicationSource(path: string, mode: DuplicationMode) {
  const segments = path.split('/')
  if (segments[0] !== 'webapp' || !duplicationRoots.includes(segments[1])) return false
  if (classifySource(path) !== 'source') return false
  if (path.endsWith('.vue')) return mode !== 'duplicates-composables'
  if (mode === 'duplicates-templates' || !/\.[jt]s$/.test(path)) return false
  return (
    segments.includes('composables') ||
    (mode === 'duplicates-logic' && segments.includes('services'))
  )
}

function readSource(imageRoot: string, path: string) {
  const full = join(imageRoot, path)
  if (!existsSync(full)) throw new Error(`Source absente de l’image : ${path}`)
  return readFileSync(full, 'utf8')
}

function runTargetedDuplication(mode: DuplicationMode, root = webappRoot) {
  const imageRoot = resolve(root, '..')
  const repo = process.env.VERIFY_GIT_ROOT || imageRoot
  const sources: Record<string, string> = {}
  for (const path of discoverApplicationPaths(repo)) {
    if (!duplicationSource(path, mode)) continue
    const text = readSource(imageRoot, path)
    if (!path.endsWith('.vue')) {
      sources[path] = text
      continue
    }
    const { descriptor, errors } = parse(text, { filename: path })
    if (errors.length) throw new Error(`Composant Vue invalide (${path}) : ${errors.join('; ')}`)
    const block = mode === 'duplicates-templates' ? descriptor.template : descriptor.scriptSetup
    if (block) {
      // Preserve source line numbers without introducing text into the compared fragment.
      sources[path] = '\n'.repeat(block.loc.start.line - 1) + block.content
    }
  }
  if (!Object.keys(sources).length) throw new Error('Périmètre de duplication vide')
  const result = { findings: findDuplicates(sources, new Set(Object.keys(sources))), blocking: [] }
  const directory = writeReport(root, mode, { mode, ...result })
  for (const { first, firstLine, second, secondLine, lines } of result.findings) {
    process.stdout.write(`${first}:${firstLine} ↔ ${second}:${secondLine} (${lines} lignes)\n`)
  }
  process.stdout.write(
    `${result.findings.length} signalement(s), 0 erreur(s) bloquante(s). Rapport : ${directory}\n`,
  )
  return result
}

function writeReport(root: string, prefix: string, report: object) {
  const output = join(root, '.tmp/quality/source-quality')
  mkdirSync(output, { recursive: true })
  const directory = mkdtempSync(join(output, `${prefix}-`))
  writeFileSync(join(directory, 'summary.json'), JSON.stringify(report, null, 2) + '\n')
  return directory
}

export function runSourceQuality(
  mode: 'functions-debug' | 'duplicates',
  target: string,
  root = webappRoot,
) {
  const repo = process.env.VERIFY_GIT_ROOT || resolve(root, '..')
  const selection = discoverApplicationFiles(repo, target)
  if (!selection.source.length) throw new Error('Périmètre applicatif vide')
  const imageRoot = resolve(root, '..')
  const read = (paths: string[]) =>
    Object.fromEntries(paths.map((path) => [path, readSource(imageRoot, path)]))
  const source = read(selection.source)
  const comparison = mode === 'duplicates' ? read(selection.comparison) : {}
  const allExceptions = JSON.parse(
    readFileSync(join(imageRoot, 'codebase-integrity/commun/debugger-exceptions.json'), 'utf8'),
  ) as DebuggerException[]
  if (!Array.isArray(allExceptions)) throw new Error('Liste des exceptions invalide')
  const applicable = new Set(
    selectApplicationFiles(
      allExceptions.map((item) => item.path),
      target,
    ).source,
  )
  const exceptions = allExceptions.filter((item) => applicable.has(item.path))
  const result = evaluateSourceQuality(
    source,
    comparison,
    mode,
    exceptions,
    new Date().toISOString().slice(0, 10),
  )
  const directory = writeReport(root, `${mode}-${target}`, {
    target,
    mode,
    ...result,
    exclusions: selection.excluded,
  })
  process.stdout.write(
    `${result.findings.length} signalement(s), ${result.blocking.length} erreur(s) bloquante(s). Rapport : ${directory}\n`,
  )
  if (process.env.VERBOSE === '1') {
    for (const finding of result.findings) {
      if ('first' in finding) {
        process.stdout.write(
          `  ${finding.first}:${finding.firstLine} ↔ ${finding.second}:${finding.secondLine} (${finding.lines} lignes)\n`,
        )
        continue
      }
      const location = `${finding.path}:${finding.line}`
      const measure = finding.value === undefined ? '' : ` : ${finding.value}`
      const status =
        'exceptions' in result && result.exceptions?.includes(location)
          ? ' (exception explicite)'
          : ''
      process.stdout.write(`  ${location} [${finding.rule}]${measure}${status}\n`)
    }
  }
  if (result.blocking.length) process.exitCode = 1
  return result
}

if (import.meta.main) {
  try {
    const mode = process.argv[2]
    if (isDuplicationMode(mode)) runTargetedDuplication(mode)
    else if (mode === 'functions-debug' || mode === 'duplicates')
      runSourceQuality(mode, process.env.GD_TARGET || 'showcase-immobilier')
    else throw new Error('Mode de contrôle invalide')
  } catch (error) {
    console.error(error)
    process.exitCode = 1
  }
}
