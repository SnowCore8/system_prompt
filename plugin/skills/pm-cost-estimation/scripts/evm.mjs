#!/usr/bin/env node
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const FIELDS = ['pv', 'ev', 'ac', 'bac'];
const USAGE =
  'Usage: node scripts/evm.mjs --pv <planned value> --ev <earned value> --ac <actual cost> --bac <budget at completion>';

function round(value) {
  return value === null ? null : Number(value.toFixed(2));
}

function parseValue(name, raw) {
  const value = typeof raw === 'string' && raw.trim() !== '' ? Number(raw) : raw;
  if (typeof value !== 'number' || !Number.isFinite(value) || value < 0) {
    throw new Error(`${name} must be a non-negative finite number`);
  }
  if (name === 'bac' && value <= 0) {
    throw new Error('bac must be greater than zero');
  }
  return value;
}

/**
 * Calculate standard earned-value metrics from PV, EV, AC, and BAC.
 * @param {{pv: number|string, ev: number|string, ac: number|string, bac: number|string}} input
 * @returns {object} raw inputs and rounded metrics; unavailable metrics are null
 */
export function calculateEvm(input) {
  if (!input || typeof input !== 'object') {
    throw new Error('input must be an object with pv, ev, ac, and bac');
  }
  const values = {};
  for (const field of FIELDS) {
    values[field] = parseValue(field, input[field]);
  }
  const { pv, ev, ac, bac } = values;
  const sv = ev - pv;
  const cv = ev - ac;
  const spi = pv === 0 ? null : ev / pv;
  const cpi = ac === 0 ? null : ev / ac;
  const eac = cpi === null || cpi <= 0 ? null : bac / cpi;
  const etc = eac === null ? null : eac - ac;
  const vac = eac === null ? null : bac - eac;
  const remainingBudget = bac - ac;
  const tcpi = remainingBudget <= 0 ? null : (bac - ev) / remainingBudget;
  const percentComplete = ev / bac;
  return {
    inputs: values,
    sv: round(sv),
    cv: round(cv),
    spi: round(spi),
    cpi: round(cpi),
    eac: round(eac),
    etc: round(etc),
    vac: round(vac),
    tcpi: round(tcpi),
    percentComplete: round(percentComplete * 100),
    scheduleStatus: sv < 0 ? 'behind' : sv > 0 ? 'ahead' : 'on_plan',
    costStatus: cv < 0 ? 'over' : cv > 0 ? 'under' : 'on_budget',
    eacAssumption: 'BAC / CPI; assumes current cost efficiency continues',
  };
}

function parseArgs(argv) {
  const values = {};
  for (let index = 0; index < argv.length; index += 1) {
    const token = argv[index];
    if (token === '--help' || token === '-h') return null;
    if (!token.startsWith('--')) {
      throw new Error(`unexpected argument: ${token}`);
    }
    const body = token.slice(2);
    const equals = body.indexOf('=');
    const name = equals === -1 ? body : body.slice(0, equals);
    if (!FIELDS.includes(name)) {
      throw new Error(`unknown option: --${name}`);
    }
    let value;
    if (equals !== -1) {
      value = body.slice(equals + 1);
    } else {
      value = argv[index + 1];
      index += 1;
      if (value === undefined || value.startsWith('--')) {
        throw new Error(`missing value for --${name}`);
      }
    }
    values[name] = value;
  }
  const missing = FIELDS.filter((field) => values[field] === undefined);
  if (missing.length > 0) {
    throw new Error(`missing required option(s): ${missing.map((field) => `--${field}`).join(', ')}`);
  }
  return values;
}

function main() {
  try {
    const args = parseArgs(process.argv.slice(2));
    if (args === null) {
      console.log(USAGE);
      return;
    }
    const result = calculateEvm(args);
    console.log(JSON.stringify(result, null, 2));
  } catch (error) {
    console.error(`error: ${error.message}`);
    console.error(USAGE);
    process.exitCode = 2;
  }
}

if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  main();
}
