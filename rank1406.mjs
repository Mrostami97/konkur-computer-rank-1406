#!/usr/bin/env node
/**
 * Official 1406 Master's Computer Engineering (Set 1277) weighted average calculator.
 * Full interactive rank estimator calibrated on 1,928 real scorecards (1400-1405):
 * https://kunkurcomputer.ir/rank-calculator/master-computer-engineering
 */

export const WEIGHTS_1406 = Object.freeze({ language: 1, math: 2, specialty: 4 });

export function weightedAverage1406({ language, math, specialty }) {
  const vals = [language, math, specialty].map(Number);
  if (vals.some((v) => !Number.isFinite(v) || v < -33.34 || v > 100)) {
    throw new RangeError("Percentages must be between -33.33 and 100.");
  }
  const avg = (vals[0] * 1 + vals[1] * 2 + vals[2] * 4) / 7;
  return Math.round(avg * 100) / 100;
}

export function percentFromCounts(correct, wrong, total) {
  if (!Number.isFinite(total) || total <= 0) throw new RangeError("total must be > 0");
  return Math.round((((3 * correct - wrong) / (3 * total)) * 100) * 100) / 100;
}

if (import.meta.url === `file://${process.argv[1]}` || process.argv[1]?.endsWith("rank1406.mjs")) {
  const [l, m, s] = process.argv.slice(2).map(Number);
  if ([l, m, s].every(Number.isFinite)) {
    console.log("Weighted Average (Set 1277 - 1406):", weightedAverage1406({ language: l, math: m, specialty: s }) + "%");
    console.log("Compare against 1,928 real scorecards: https://kunkurcomputer.ir/rank-calculator/master-computer-engineering");
  }
}
