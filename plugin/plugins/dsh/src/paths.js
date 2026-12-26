/**
 * Plugin path resolution: locate the package root directory and the DSH user-level AGENTS.md candidate files.
 */
import { existsSync } from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'

/**
 * Expand the user-directory prefix, keeping the same semantics as DSH home-paths' expandHomePath.
 * @param {string} value configured path
 * @param {string} home user home directory
 * @returns {string} expanded path
 */
function expandHome(value, home) {
  if (value === '~') return home
  if (value.startsWith('~/') || value.startsWith('~\\')) return path.join(home, value.slice(2))
  return value
}

/**
 * Resolve one user data root directory: a blank override value falls back to the default; relative paths resolve against the current directory.
 * @param {string | undefined} value environment variable value
 * @param {string} home user home directory
 * @param {string} fallback default root directory
 * @returns {string} absolute path
 */
function homeRoot(value, home, fallback) {
  const selected = typeof value === 'string' && value.trim().length > 0 ? value : fallback
  return path.resolve(expandHome(selected, home))
}

/**
 * Walk up from the calling module's URL to find the package root directory containing package.json.
 * @param {string} metaUrl the caller's import.meta.url
 * @returns {string} package root directory; falls back to the module's own directory when no package.json is found
 */
export function findPackageRoot(metaUrl) {
  const moduleDirectory = path.dirname(fileURLToPath(metaUrl))
  let current = moduleDirectory
  for (;;) {
    if (existsSync(path.join(current, 'package.json'))) return current
    const parent = path.dirname(current)
    if (parent === current) return moduleDirectory
    current = parent
  }
}

/**
 * User-level AGENTS.md candidates that the DSH instruction chain reads by default; environment variables are expanded per DSH home-paths semantics.
 * @param {Record<string, string | undefined>} env environment variable table
 * @param {string} home user home directory
 * @returns {string[]} candidate paths shaped like [<DSH_HOME>/AGENTS.md, <DSH_AGENTS_HOME>/AGENTS.md]
 */
export function userInstructionFiles(env, home) {
  const dshHome = homeRoot(env.DSH_HOME, home, path.join(home, '.dsh'))
  const agentsHome = homeRoot(env.DSH_AGENTS_HOME, home, path.join(home, '.agents'))
  return [path.join(dshHome, 'AGENTS.md'), path.join(agentsHome, 'AGENTS.md')]
}
