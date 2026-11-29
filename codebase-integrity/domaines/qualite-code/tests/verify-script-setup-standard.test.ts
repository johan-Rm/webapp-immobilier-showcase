import { mkdirSync, rmSync, writeFileSync } from 'node:fs'
import { join } from 'node:path'
import { fileURLToPath } from 'node:url'

import { afterEach, beforeEach, describe, expect, test } from 'bun:test'

import { isFrontendFile } from '../../../commun/validation-rules'
import {
  checkFile,
  extractScriptBlock,
  findViolations,
  scanSections,
} from '../scripts/verify-script-setup-standard'

const TMP = join(fileURLToPath(new URL('.', import.meta.url)), '.tmp-test-script-setup-standard')

function write(rel: string, content: string): string {
  const full = join(TMP, rel)
  mkdirSync(join(TMP, rel.split('/').slice(0, -1).join('/')), {
    recursive: true,
  })
  writeFileSync(full, content, 'utf-8')
  return full
}

const ALL_SECTIONS = `
// 1. Imports
// 2. Types et constantes statiques
// 3. Props et emits
// 4. Composables, stores, routeur
// 5. Etat local
// 6. Data inputs
// 7. Validation et helpers purs
// 8. Computed UI-ready
// 9. Actions et handlers
// 10. Watch et watchEffect
// 11. Metadonnees ecran ou page
// 12. Lifecycle
`

beforeEach(() => mkdirSync(TMP, { recursive: true }))
afterEach(() => rmSync(TMP, { recursive: true, force: true }))

// --- extractScriptBlock ---

describe('extractScriptBlock', () => {
  test('extrait le bloc <script setup lang="ts"> et calcule le lineOffset', () => {
    const content = `<template><div/></template>\n<script setup lang="ts">\nconst x = 1\n</script>`
    const result = extractScriptBlock(content)
    expect(result).not.toBeNull()
    expect(result!.text).toContain('const x = 1')
    expect(result!.lineOffset).toBe(1)
  })

  test('retourne null si pas de bloc script', () => {
    expect(extractScriptBlock('<template><div/></template>')).toBeNull()
  })

  test('fonctionne sur un bloc <script> sans attributs (fallback)', () => {
    const result = extractScriptBlock('<script>\nconst y = 2\n</script>')
    expect(result).not.toBeNull()
    expect(result!.text).toContain('const y = 2')
  })
})

// --- scanSections ---

describe('scanSections et findViolations', () => {
  test('accepte les sections facultatives en ordre, y compris répétées', () => {
    const sections = scanSections('// 1. Imports\n// 1. Imports\n// 5. Etat')
    expect(sections).toEqual([
      { num: 1, line: 1 },
      { num: 1, line: 2 },
      { num: 5, line: 3 },
    ])
    expect(findViolations(sections, 0, 'f.vue')).toEqual([])
  })

  test('refuse un marqueur répété après un numéro supérieur', () => {
    const sections = scanSections('// 1. Imports\n// 2. Types\n// 1. Imports')
    expect(findViolations(sections, 10, 'f.vue')).toEqual([
      {
        file: 'f.vue',
        rule: 2,
        line: 13,
        message: "// 1. apparaît après // 2. — les sections doivent être dans l'ordre croissant",
      },
    ])
  })

  test('accepte un marqueur indenté et conserve sa ligne', () => {
    expect(scanSections('\n  // 5. Etat')).toEqual([{ num: 5, line: 2 }])
  })

  test('ignore les nombres hors plage', () => {
    expect(scanSections('// 0. Avant\n// 13. Après\n// 1. Imports')).toEqual([{ num: 1, line: 3 }])
  })

  test('refuse un script non vide sans marqueur et accepte un script vide', () => {
    expect(findViolations([], 10, 'f.vue')[0]).toMatchObject({ rule: 1, line: 11 })
    expect(findViolations([], 0, 'f.vue', false)).toEqual([])
  })
})

// --- checkFile (intégration) ---

describe('checkFile', () => {
  test("aucune violation sur un fichier avec les 12 sections dans l'ordre", () => {
    const file = write(
      'components/Complete.vue',
      `<template><div/></template>\n<script setup lang="ts">${ALL_SECTIONS}</script>`,
    )
    expect(checkFile(file)).toHaveLength(0)
  })

  test("règle 1 — violation si le fichier n'a aucun commentaire de section", () => {
    const file = write(
      'components/Empty.vue',
      `<template><div/></template>\n<script setup lang="ts">\nconst x = 1\n</script>`,
    )
    const v = checkFile(file)
    expect(v).toHaveLength(1)
    expect(v[0]!.rule).toBe(1)
  })

  test('règle 2 — violation si les sections sont dans le mauvais ordre', () => {
    const outOfOrder = `
// 1. Imports
// 3. Props et emits
// 2. Types et constantes statiques
// 4. Composables, stores, routeur
// 5. Etat local
// 6. Data inputs
// 7. Validation et helpers purs
// 8. Computed UI-ready
// 9. Actions et handlers
// 10. Watch et watchEffect
// 11. Metadonnees ecran ou page
// 12. Lifecycle
`
    const file = write(
      'components/OutOfOrder.vue',
      `<template><div/></template>\n<script setup lang="ts">${outOfOrder}</script>`,
    )
    const v = checkFile(file)
    expect(v.some((x) => x.rule === 2)).toBe(true)
  })

  test('accepte un script vide', () => {
    const file = write('components/Vide.vue', '<script setup lang="ts">  \n </script>')
    expect(checkFile(file)).toEqual([])
  })

  test('accepte un sous-ensemble de sections en ordre', () => {
    const file = write(
      'components/Partiel.vue',
      '<script setup lang="ts">\n// 4. Composables\nconst x = 1\n</script>',
    )
    expect(checkFile(file)).toEqual([])
  })

  test("retourne [] si le fichier n'a pas de bloc script", () => {
    const file = write('components/NoScript.vue', '<template><div/></template>')
    expect(checkFile(file)).toHaveLength(0)
  })

  test('retourne [] si le fichier est illisible', () => {
    expect(checkFile('/nonexistent/File.vue')).toHaveLength(0)
  })
})

describe('périmètre frontend indépendamment de la cible active', () => {
  test('inclut dashboard, site inactif et catalogue, exclut les racines', () => {
    const root = '/workspace/webapp'
    const sections = ['components', 'pages', 'layouts']
    for (const path of [
      'dashboard/app/pages/index.vue',
      'sites/client-2/app/components/Probe.vue',
      'base/real-estate/layouts/Probe.vue',
    ])
      expect(isFrontendFile(`${root}/${path}`, sections, root)).toBe(true)
    for (const path of [
      'dashboard/app/app.vue',
      'sites/client-2/app/error.vue',
      'dashboard/app/composables/Probe.vue',
    ])
      expect(isFrontendFile(`${root}/${path}`, sections, root)).toBe(false)
  })
})
