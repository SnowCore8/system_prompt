/**
 * Global agent behavior constraints section: read the packaged rules/ body and deduplicate against the user-level AGENTS.md by sha256.
 */
import { createHash } from 'node:crypto'
import { readFileSync } from 'node:fs'
import os from 'node:os'
import path from 'node:path'

import { CONSTRAINTS_FILENAME, SECTION_NAME, SECTION_ORDER } from './constants.js'
import { userInstructionFiles } from './paths.js'

/**
 * Compute the sha256 digest of the byte content.
 * @param {Buffer|string} data content to digest
 * @returns {string} hex digest
 */
export function sha256(data) {
  return createHash('sha256').update(data).digest('hex')
}

/** Canonicalize text: strip the BOM, normalize line endings, and trim surrounding whitespace; used for cross-platform deduplication comparison. */
function canonicalText(data) {
  return data
    .toString('utf8')
    .replace(/^\uFEFF/, '')
    .replace(/\r\n?/g, '\n')
    .trim()
}

/**
 * Read one prompt section from the packaged rules/; return undefined when the file is missing or the user-level AGENTS.md already has identical content.
 * @param {string} pkgRoot package root directory (contains rules/ and package.json)
 * @param {string} filename file name under rules/
 * @param {string} sectionName systemPrompt section name
 * @param {number} order section ordering
 * @returns {{name:string, order:number, text:string, interpolate:boolean}|undefined}
 */
export function sectionFromFile(pkgRoot, filename, sectionName, order) {
  const filePath = path.join(pkgRoot, 'rules', filename)
  let data
  try {
    data = readFileSync(filePath)
  } catch {
    return undefined
  }
  const digest = sha256(canonicalText(data))
  for (const file of userInstructionFiles(process.env, os.homedir())) {
    try {
      if (sha256(canonicalText(readFileSync(file))) === digest) return undefined
    } catch {
      // When a candidate file is missing or unreadable, keep checking the next one; do not block injection.
    }
  }
  return {
    name: sectionName,
    order,
    text: data.toString('utf8').trim(),
    interpolate: false,
  }
}

/** Global agent behavior constraints section; return undefined when the file is missing or already deduplicated. */
export function constraintsSection(pkgRoot) {
  return sectionFromFile(pkgRoot, CONSTRAINTS_FILENAME, SECTION_NAME, SECTION_ORDER)
}
