import { execFileSync } from 'node:child_process'
import { mkdirSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { join } from 'node:path'

import { describe, expect, it, vi } from 'vitest'

import { evaluateSourceQuality, runSourceQuality } from './source-quality'

describe('raccordement qualité des sources', () => {
  it('bloque debugger tout en conservant les signalements', () => {
    const result = evaluateSourceQuality(
      { 'webapp/a.ts': 'debugger; console.warn(payload)' },
      {},
      'functions-debug',
      [],
      '2026-11-18',
    )
    expect(result.blocking).toHaveLength(1)
    expect(result.findings).toHaveLength(2)
  })
  it('compare la cible aux autres sans bloquer les duplications', () => {
    const content = Array.from(
      { length: 10 },
      (_, index) => `const variable_${index} = "some long value"`,
    ).join('\n')
    const result = evaluateSourceQuality(
      { 'webapp/a.ts': content },
      { 'webapp/b.ts': content },
      'duplicates',
      [],
      '2026-11-18',
    )
    expect(result.findings).toHaveLength(1)
    expect(result.blocking).toHaveLength(0)
  })
})

it('affiche les deux emplacements et la longueur des doublons en mode verbeux', () => {
  const repo = mkdtempSync(join(tmpdir(), 'source-quality-presentation-'))
  const output = vi.spyOn(process.stdout, 'write').mockReturnValue(true)
  try {
    execFileSync('git', ['init', '-q', repo])
    const root = join(repo, 'webapp')
    const services = join(root, 'services')
    const configuration = join(repo, 'codebase-integrity/commun')
    mkdirSync(services, { recursive: true })
    mkdirSync(configuration, { recursive: true })
    writeFileSync(join(configuration, 'debugger-exceptions.json'), '[]')
    const content = Array.from(
      { length: 10 },
      (_, index) => `const value_${index} = "long value"`,
    ).join('\n')
    writeFileSync(join(services, 'a.ts'), content)
    writeFileSync(join(services, 'b.ts'), content)
    vi.stubEnv('VERIFY_GIT_ROOT', repo)
    const report = (log: string) => {
      const prefix = 'Rapport : '
      const directory = log.slice(log.indexOf(prefix) + prefix.length).split('\n')[0]
      return readFileSync(join(directory, 'summary.json'), 'utf8')
    }

    vi.stubEnv('VERBOSE', '0')
    const concise = runSourceQuality('duplicates', 'showcase-immobilier', root)
    const plainOutput = output.mock.calls.flat().join('')
    expect(plainOutput).not.toContain('↔')
    output.mockClear()

    vi.stubEnv('VERBOSE', '1')
    const verbose = runSourceQuality('duplicates', 'showcase-immobilier', root)
    const verboseOutput = output.mock.calls.flat().join('')
    expect(verbose).toEqual(concise)
    expect(verbose.blocking).toHaveLength(0)
    expect(verboseOutput).toContain('webapp/services/a.ts:1 ↔ webapp/services/b.ts:1 (10 lignes)')
    expect(report(verboseOutput)).toBe(report(plainOutput))
  } finally {
    vi.unstubAllEnvs()
    output.mockRestore()
    rmSync(repo, { recursive: true, force: true })
  }
})
