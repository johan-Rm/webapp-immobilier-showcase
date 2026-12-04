import type * as applicationScope from '../../../codebase-integrity/commun/application-scope'

import { tmpdir } from 'node:os'
import { join } from 'node:path'

import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'

import { coverageEnvironment, requireCoverage, runCoverage, summarizeCoverage } from './coverage'
import { runOwned } from './mutation'

// Garder ce fichier dans la famille unitaire : ces E/S ne concernent que les fixtures.
const { mkdtempSync, readdirSync, rmSync, writeFileSync } = await import('node:fs')

vi.mock('../../../codebase-integrity/commun/application-scope', async (importOriginal) => ({
  ...(await importOriginal<typeof applicationScope>()),
  discoverApplicationFiles: () => ({ source: ['webapp/shared/a.ts'], excluded: [] }),
}))
vi.mock('./mutation', () => ({ runOwned: vi.fn() }))
vi.mock('./run', () => ({
  buildPlan: ({ family }: { family: string }, cwd: string) => {
    const env = { VERIFY_FAMILY: family }
    const commands = [
      { executable: 'node', args: ['node_modules/vitest/vitest.mjs', 'run', family], cwd, env },
    ]
    if (family === 'unit')
      commands.push({ executable: 'bun', args: ['test', 'server/example.test.ts'], cwd, env })
    return { commands }
  },
}))

describe('bilan de couverture', () => {
  const locations = {
    0: { start: { line: 1, column: 0 }, end: { line: 1, column: 10 } },
    1: { start: { line: 2, column: 0 }, end: { line: 2, column: 10 } },
  }
  it('transmet le dépôt Git monté aux processus de test', () => {
    expect(coverageEnvironment({ GD_TARGET: 'dashboard' }, '/repo')).toEqual({
      GD_TARGET: 'dashboard',
      VERIFY_GIT_ROOT: '/repo',
      AIDE_GIT_ROOT: '/repo',
    })
  })
  it('distingue les sources exécutées, non couvertes et non mesurables', () => {
    const result = summarizeCoverage(
      ['webapp/shared/a.ts', 'webapp/shared/b.ts', 'webapp/shared/c.vue'],
      [
        {
          a: { path: '/tmp/app/shared/a.ts', s: { 0: 1, 1: 0 }, statementMap: locations },
          b: { path: '/tmp/app/shared/b.ts', s: { 0: 0 }, statementMap: locations },
        },
      ],
      '/tmp/app',
    )
    expect(result.map((item) => item.status)).toEqual(['mesuré', 'non-couvert', 'non-mesurable'])
    expect(result[0].uncovered).toEqual([locations[1]])
  })
  it('refuse une couverture vide tout en acceptant une source non couverte', () => {
    expect(() => requireCoverage([])).toThrow('Mesure de couverture vide')
    expect(() => requireCoverage([{ status: 'non-mesurable' }])).toThrow(
      'Mesure de couverture vide',
    )
    expect(() => requireCoverage([{ status: 'non-couvert' }])).not.toThrow()
  })
  it('refuse les mesures non numériques', () => {
    expect(() =>
      summarizeCoverage(
        ['webapp/a.ts'],
        [{ a: { path: '/tmp/app/a.ts', s: { 0: Number.NaN }, statementMap: locations } }],
        '/tmp/app',
      ),
    ).toThrow('Couverture invalide')
  })
  it('réunit les exécutions sans compter deux fois une instruction', () => {
    const file = { path: '/tmp/app/a.ts', s: { 0: 0, 1: 1 }, statementMap: locations }
    const result = summarizeCoverage(
      ['webapp/a.ts'],
      [{ a: file }, { a: { ...file, s: { 0: 1, 1: 0 } } }],
      '/tmp/app',
    )
    expect(result[0]).toMatchObject({ statements: 2, executed: 2 })
  })
})

describe('parcours manuel avec couverture', () => {
  const execute = vi.mocked(runOwned)
  let root: string

  beforeEach(() => {
    root = mkdtempSync(join(tmpdir(), 'coverage-manual-test-'))
    execute.mockImplementation(async (executable, args) => {
      if (executable !== 'node') return
      const directory = args
        .find((arg) => arg.startsWith('--coverage.reportsDirectory='))
        ?.slice('--coverage.reportsDirectory='.length)
      if (!directory) throw new Error('Dossier de couverture absent de la commande')
      const path = join(root, 'shared/a.ts')
      writeFileSync(
        join(directory, 'coverage-final.json'),
        JSON.stringify({
          [path]: {
            path,
            s: { 0: 1 },
            statementMap: { 0: { start: { line: 1 }, end: { line: 1 } } },
          },
        }),
      )
    })
  })

  afterEach(() => {
    execute.mockReset()
    rmSync(root, { recursive: true, force: true })
  })

  it('exécute les deux familles Node une fois sous V8 et garde Bun séparé', async () => {
    const result = await runCoverage('showcase-immobilier', root, { withBun: true })
    expect(execute.mock.calls.map(([executable, args]) => [executable, args[2]])).toEqual([
      ['node', 'unit'],
      ['bun', undefined],
      ['node', 'integration'],
    ])
    for (const [executable, args] of execute.mock.calls) {
      if (executable === 'node') expect(args).toContain('--coverage.provider=v8')
      else expect(args).toEqual(['test', 'server/example.test.ts'])
    }
    const output = join(root, '.tmp/quality/coverage')
    const [report] = readdirSync(output)
    expect(readdirSync(join(output, report!)).sort()).toEqual([
      'integration.json',
      'summary.json',
      'unit.json',
    ])
    expect(result.notRun.some((reason) => reason.startsWith('Bun'))).toBe(false)
  })

  it('ne lance pas Bun via la couverture autonome', async () => {
    const result = await runCoverage('showcase-immobilier', root)
    expect(execute.mock.calls.map(([executable]) => executable)).toEqual(['node', 'node'])
    expect(result.notRun[0]).toMatch(/^Bun/)
  })

  it('propage un échec Bun', async () => {
    execute.mockImplementationOnce(async () => {})
    execute.mockRejectedValueOnce(new Error('Échec Bun'))
    await expect(runCoverage('showcase-immobilier', root, { withBun: true })).rejects.toThrow(
      'Échec Bun',
    )
  })

  it('refuse de réussir si le rapport Vitest est manquant', async () => {
    execute.mockImplementation(async () => {})
    await expect(runCoverage('showcase-immobilier', root, { withBun: true })).rejects.toThrow(
      'coverage-final.json',
    )
  })
})
