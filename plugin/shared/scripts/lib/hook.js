/**
 * Hook runtime: read stdin, parse the payload, and emit hookSpecificOutput.
 *
 * The two injection scripts share the same input/output contract; all failures are handled silently, the exit code stays 0,
 * and the host session is not blocked. process.exit is not used here, to avoid truncating stdout that has not been flushed yet.
 */

import { realpathSync } from 'node:fs';
import { resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

/**
 * Read the JSON payload on stdin.
 * Returns null when reading or parsing fails, or when the result is not a plain object.
 *
 * @returns {Promise<Record<string, unknown> | null>}
 */
export async function readPayload() {
  try {
    const chunks = [];
    for await (const chunk of process.stdin) {
      chunks.push(typeof chunk === 'string' ? Buffer.from(chunk) : chunk);
    }
    const payload = JSON.parse(Buffer.concat(chunks).toString('utf-8'));
    if (typeof payload !== 'object' || payload === null || Array.isArray(payload)) {
      return null;
    }
    return payload;
  } catch {
    return null;
  }
}

/**
 * Emit additionalContext per the host contract.
 * JSON escapes newlines; the parsed string still keeps the original newlines.
 *
 * @param {string} event
 * @param {string} text
 */
export function emitContext(event, text) {
  const output = {
    hookSpecificOutput: {
      hookEventName: event,
      additionalContext: text,
    },
  };
  process.stdout.write(`${JSON.stringify(output)}\n`);
}

/**
 * Read the payload and run the handler.
 * Any exception is swallowed silently; the exit code is fixed at 0, and Node exits naturally after stdout is flushed.
 *
 * @param {(payload: Record<string, unknown>) => void | Promise<void>} handler
 * @returns {Promise<void>}
 */
export async function runHook(handler) {
  try {
    const payload = await readPayload();
    if (payload === null) {
      return;
    }
    await handler(payload);
  } catch {
    // Silent: a hook failure must not block the session
  } finally {
    process.exitCode = 0;
  }
}

/**
 * Decide whether the current module is being executed directly (rather than imported by a test or script).
 *
 * @param {string} metaUrl
 * @returns {boolean}
 */
export function isMain(metaUrl) {
  const entry = process.argv[1];
  if (!entry) {
    return false;
  }
  try {
    // The host may invoke this script through a symlinked path: Node's ESM loader resolves import.meta.url
    // to the real path, while argv[1] keeps the symlinked path, so resolve both sides to real paths before comparing.
    return realpathSync(resolve(entry)) === realpathSync(fileURLToPath(metaUrl));
  } catch {
    return false;
  }
}
