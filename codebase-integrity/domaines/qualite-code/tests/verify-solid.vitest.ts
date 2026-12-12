import { execFileSync, spawnSync } from 'node:child_process'
import { mkdirSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { join, resolve } from 'node:path'

import { describe, expect, it } from 'vitest'

import { diagnosticLimit } from '../../../commun/console-context'
import {
  analyzeComposableSource,
  countComposableReturns,
  solidExitCode,
} from '../scripts/verify-solid'

const keys = 'a,b,c,d,e,f,g,h,i'
it('affiche tous les diagnostics peu nombreux et abrège les ensembles volumineux', () => {
  expect(diagnosticLimit(4)).toBe(4)
  expect(diagnosticLimit(8)).toBe(8)
  expect(diagnosticLimit(9)).toBe(3)
})

describe('taille réelle de l’interface des composables', () => {
  it('compte données et fonctions indépendamment du formatage', () => {
    expect(countComposableReturns(`export const useOffers = () => ({${keys}, load(){}})`)).toEqual([
      { name: 'useOffers', count: 10, complete: true },
    ])
  })
  it('compte les clés uniques et non les sous-propriétés', () => {
    expect(
      countComposableReturns(
        'export function useOffer(){return {a:{x:1,y:2}, load(){}, ["b"]:1, a:2}}',
      )[0].count,
    ).toBe(3)
  })
  it('résout un objet local et les spreads statiques', () => {
    expect(
      countComposableReturns(
        'const base = {a:1,b:2}; export function useOffer(){const api={...base, c:3};return api as const}',
      )[0],
    ).toEqual({ name: 'useOffer', count: 3, complete: true })
  })
  it('analyse chaque branche sans compter les retours des fonctions internes', () => {
    const results = countComposableReturns(
      `export function useOffer(){function helper(){return {${keys}}} if (ready) return {a:1}; return {${keys}}}`,
    )
    expect(results.map((r) => r.count)).toEqual([1, 9])
  })
  it('signale un retour dynamique et un spread inconnu', () => {
    expect(countComposableReturns('export const useOffer=()=> makeApi()')[0].complete).toBe(false)
    expect(countComposableReturns('export const useOffer=()=> ({...unknown,a:1})')[0]).toEqual({
      name: 'useOffer',
      count: 1,
      complete: false,
    })
  })
  it('ne prétend pas résoudre un objet modifié ou un paramètre masquant une constante', () => {
    expect(
      countComposableReturns(
        'export function useOffer(){const api={a:1}; delete api.a; return api}',
      )[0].complete,
    ).toBe(false)
    expect(
      countComposableReturns('const api={a:1};export function useOffer(api){return api}')[0]
        .complete,
    ).toBe(false)
  })
  it('ne prend pas une fonction utilitaire pour un composable', () => {
    expect(countComposableReturns(`export function helper(){return {${keys}}}`)).toEqual([])
  })
  it('ne masque pas une erreur de syntaxe', () => {
    expect(() => countComposableReturns('export function useOffer( {')).toThrow()
  })
  it('conserve les avertissements non bloquants et bloque les erreurs', () => {
    expect(
      solidExitCode([{ file: 'Large.vue', rule: 'app-large-component', message: '201 lignes' }]),
    ).toBe(0)
    expect(
      solidExitCode([
        {
          file: 'useOffer.ts',
          rule: 'app-composable-many-returns',
          message: 'Lecture impossible',
          severity: 'error',
        },
      ]),
    ).toBe(1)
  })
})

describe('signalement du seuil des composables', () => {
  it('ne signale pas huit propriétés et avertit pour neuf sans bloquer', () => {
    expect(
      analyzeComposableSource('useOffer.ts', 'export const useOffer=()=>({a,b,c,d,e,f,g,h})'),
    ).toEqual([])
    const findings = analyzeComposableSource('useOffer.ts', `export const useOffer=()=>({${keys}})`)
    expect(findings).toHaveLength(1)
    expect(findings[0]).toMatchObject({ severity: 'warning', count: 9, complete: true })
    expect(solidExitCode(findings)).toBe(0)
  })
  it('signale un comptage incomplet, y compris au-delà du seuil', () => {
    const findings = analyzeComposableSource(
      'useOffer.ts',
      `export const useOffer=()=>({${keys},...unknown})`,
    )
    expect(findings[0]).toMatchObject({ severity: 'warning', count: 9, complete: false })
    expect(findings[0].message).toContain('comptage incomplet')
    expect(solidExitCode(findings)).toBe(0)
  })
})

it('restitue ensemble l’erreur et l’avertissement SOLID sans modifier le rapport', () => {
  const root = mkdtempSync(join(tmpdir(), 'solid-presentation-'))
  try {
    execFileSync('git', ['init', '-q', root])
    const app = join(root, 'webapp')
    const composables = join(app, 'sites/client-a/app/composables')
    mkdirSync(composables, { recursive: true })
    writeFileSync(join(composables, 'useBad.ts'), 'export function useBad( {')
    writeFileSync(
      join(composables, 'useLarge.ts'),
      'export function useLarge() { return {a:1,b:2,c:3,d:4,e:5,f:6,g:7,h:8,i:9} }',
    )
    const run = (verbose: string) =>
      spawnSync('bun', [resolve(import.meta.dirname, '../scripts/verify-solid.ts')], {
        encoding: 'utf8',
        env: { ...process.env, AIDE_WEBAPP_ROOT: app, AIDE_GIT_ROOT: root, VERBOSE: verbose },
      })
    const report = join(app, '.tmp/quality/solid.json')
    const concise = run('0')
    const expected = readFileSync(report, 'utf8')
    const verbose = run('1')
    expect(concise.status).toBe(1)
    expect(verbose.status).toBe(concise.status)
    expect(readFileSync(report, 'utf8')).toBe(expected)
    expect(concise.stdout).not.toContain('useLarge.ts')
    expect(verbose.stdout).toMatch(/Erreurs à corriger :[\s\S]*useBad\.ts/)
    expect(verbose.stdout).toMatch(/Avertissements à relire :[\s\S]*useLarge\.ts/)
  } finally {
    rmSync(root, { recursive: true, force: true })
  }
})
