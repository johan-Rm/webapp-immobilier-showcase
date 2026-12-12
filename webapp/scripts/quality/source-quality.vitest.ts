import { execFileSync } from 'node:child_process'
import {
  copyFileSync,
  mkdirSync,
  mkdtempSync,
  readFileSync,
  readdirSync,
  rmSync,
  writeFileSync,
} from 'node:fs'
import { tmpdir } from 'node:os'
import { delimiter, dirname, join, resolve } from 'node:path'
import { fileURLToPath } from 'node:url'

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

describe('corpus ciblés du contrôle de duplication', () => {
  it('isole les trois modes, conserve les lignes Vue et exclut les zones hors corpus', () => {
    const project = fileURLToPath(new URL('../../../', import.meta.url))
    const fixture = mkdtempSync(join(tmpdir(), 'duplication-webapp-'))
    const cli = 'webapp/scripts/quality/source-quality.ts'
    const snippet = Array.from(
      { length: 10 },
      (_, index) => `const value_${index} = "long content"`,
    ).join('\n')
    const markup = Array.from(
      { length: 10 },
      (_, index) => `<span>Template fragment ${index}</span>`,
    ).join('\n')
    const composable = 'webapp/base/example/composables/useExample.ts'
    const component = 'webapp/dashboard/components/Example.vue'
    const service = 'webapp/services/example.js'
    const siteComposable = 'webapp/sites/example/composables/useExample.js'
    const site = 'webapp/sites/example/components/Example.vue'

    const write = (path: string, content: string) => {
      const file = join(fixture, path)
      mkdirSync(dirname(file), { recursive: true })
      writeFileSync(file, content)
    }
    const pair = (first: string, firstLine: number, second: string, secondLine: number) => ({
      first,
      firstLine,
      second,
      secondLine,
      lines: 10,
    })

    try {
      execFileSync('git', ['init', '--quiet', fixture])
      for (const path of [
        cli,
        'webapp/scripts/quality/run.ts',
        'codebase-integrity/commun/application-scope.ts',
        'codebase-integrity/domaines/qualite-code/scripts/verify-duplicates.ts',
        'codebase-integrity/domaines/qualite-code/scripts/verify-functions-debug.ts',
      ]) {
        mkdirSync(dirname(join(fixture, path)), { recursive: true })
        copyFileSync(join(project, path), join(fixture, path))
      }
      write(composable, snippet)
      write(service, snippet)
      write(siteComposable, snippet)
      write(component, `<template>\n${markup}\n</template>\n<script setup>\n${snippet}\n</script>`)
      write(
        site,
        `<!-- other site -->\n<template>\n${markup}\n</template>\n<script>\n${snippet}\n</script>`,
      )
      write(
        'webapp/dashboard/components/Disjoint.vue',
        `<script>\n${snippet.split('\n').slice(0, 5).join('\n')}\n</script>\n<script setup>\n${snippet.split('\n').slice(5).join('\n')}\n</script>`,
      )
      write(
        'webapp/dashboard/components/Styled.vue',
        `<template><p /></template>\n<style>\n${snippet}\n</style>`,
      )
      for (const path of [
        'webapp/base/example/composables/example.test.ts',
        'webapp/base/example/composables/example.d.ts',
        'webapp/base/example/composables/generated/example.ts',
        'webapp/base/example/utils/example.ts',
        'webapp/other/composables/example.ts',
      ])
        write(path, snippet)

      const report = (mode: string, findings: ReturnType<typeof pair>[]) => {
        const output = execFileSync('bun', ['--no-env-file', cli, mode], {
          cwd: fixture,
          encoding: 'utf8',
          env: {
            ...process.env,
            GD_TARGET: 'invalid',
            VERIFY_GIT_ROOT: fixture,
            NODE_PATH: [
              resolve(project, 'webapp/node_modules'),
              resolve(project, 'node_modules'),
              process.env.NODE_PATH,
            ]
              .filter(Boolean)
              .join(delimiter),
          },
        })
        expect(output.split('\n').filter((line) => line.includes('↔'))).toEqual(
          findings.map(
            ({ first, firstLine, second, secondLine, lines }) =>
              `${first}:${firstLine} ↔ ${second}:${secondLine} (${lines} lignes)`,
          ),
        )
        const reports = join(fixture, 'webapp/.tmp/quality/source-quality')
        const directory = readdirSync(reports).find((entry) => entry.startsWith(`${mode}-`))
        expect(directory).toBeDefined()
        expect(JSON.parse(readFileSync(join(reports, directory!, 'summary.json'), 'utf8'))).toEqual(
          {
            mode,
            findings,
            blocking: [],
          },
        )
      }

      report('duplicates-composables', [pair(composable, 1, siteComposable, 1)])
      report('duplicates-logic', [
        pair(composable, 1, component, 14),
        pair(composable, 1, service, 1),
        pair(composable, 1, siteComposable, 1),
        pair(component, 14, service, 1),
        pair(component, 14, siteComposable, 1),
        pair(service, 1, siteComposable, 1),
      ])
      report('duplicates-templates', [pair(component, 2, site, 3)])
    } finally {
      rmSync(fixture, { recursive: true, force: true })
    }
  })
})
