import { execFileSync } from 'node:child_process'
import { mkdtempSync, mkdirSync, readFileSync, rmSync, unlinkSync, writeFileSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { join } from 'node:path'
import { fileURLToPath } from 'node:url'

import { expect, it } from 'vitest'

it('emballe et installe une archive locale avec node-pre-gyp', () => {
  const root = mkdtempSync(join(tmpdir(), 'node-pre-gyp-fixture-'))
  const binary = join(root, 'lib/binding/addon.node')
  const cli = fileURLToPath(
    new URL('../../node_modules/@mapbox/node-pre-gyp/bin/node-pre-gyp', import.meta.url),
  )
  const manifest = {
    name: 'fixture-native',
    version: '1.0.0',
    main: 'index.js',
    binary: {
      module_name: 'addon',
      module_path: './lib/binding',
      host: 'file://' + join(root, 'build/stage') + '/',
    },
  }
  try {
    mkdirSync(join(root, 'lib/binding'), { recursive: true })
    writeFileSync(join(root, 'package.json'), JSON.stringify(manifest))
    writeFileSync(binary, 'fixture')
    execFileSync(process.execPath, [cli, 'package'], {
      cwd: root,
      timeout: 15_000,
    })
    unlinkSync(binary)
    execFileSync(process.execPath, [cli, 'install', '--fallback-to-build=false'], {
      cwd: root,
      timeout: 15_000,
    })
    expect(readFileSync(binary, 'utf8')).toBe('fixture')
  } finally {
    rmSync(root, { recursive: true, force: true })
  }
})
