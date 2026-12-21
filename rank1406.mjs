#!/usr/bin/env node
/**
 * Official 1406 Master's (Set 1277: 1-2-4) & PhD (Sets 2354/2358/2247: 1-5-5 without GMAT) calculator.
 * Full interactive rank estimator calibrated on 1,982 real scorecards (1400-1405):
 * https://kunkurcomputer.ir/rank-calculator/master-computer-engineering
 * Full PhD 1406 Hub + 177 past PDFs: https://kunkurcomputer.ir/phd
 */

export const WEIGHTS_1406 = Object.freeze({ language: 1, math: 2, specialty: 4 });
export const PHD_1406_WEIGHTS = Object.freeze({
  "2354": { english: 1, math: 5, specialized: 5 },
  "2358": { english: 1, math: 5, specialized: 5 },
  "2247-cs": { english: 1, math: 2, specialized: 3 },
  "2247-bio": { english: 1, math: 0, specialized: 4 },
});

export function weightedAverage1406({ language, math, specialty }) {
  const vals = [language, math, specialty].map(Number);
  if (vals.some((v) => !Number.isFinite(v) || v < -33.34 || v > 100)) {
    throw new RangeError("Percentages must be between -33.33 and 100.");
  }
  const avg = (vals[0] * 1 + vals[1] * 2 + vals[2] * 4) / 7;
  return Math.round(avg * 100) / 100;
}

export function phdWeighted1406(setKey, { english = 0, math = 0, specialized = 0 }) {
  const w = PHD_1406_WEIGHTS[setKey];
  if (!w) throw new RangeError(`Unknown PhD 1406 set: ${setKey}`);
  const denom = w.english + w.math + w.specialized;
  return Math.round(((english * w.english + math * w.math + specialized * w.specialized) / denom) * 100) / 100;
}

export function phdStage2Score({ written100, cvGpa20, interview30, researchTrack = false }) {
  const stage2 = Math.min(50, cvGpa20 + interview30);
  const total = researchTrack ? written100 * 0.3 + (stage2 / 50) * 70 : written100 * 0.5 + stage2;
  return Math.round(total * 100) / 100;
}

export function percentFromCounts(correct, wrong, total) {
  if (!Number.isFinite(total) || total <= 0) throw new RangeError("total must be > 0");
  return Math.round((((3 * correct - wrong) / (3 * total)) * 100) * 100) / 100;
}

/**
 * Compute required net correct answers & (right, wrong, blank) combination for a target %.
 * Interactive tool: https://kunkurcomputer.ir/percent-calculator
 */
export function reverseNetTarget({ targetPct, total, expectedErrorRate = 0.15 }) {
  if (!Number.isFinite(total) || total <= 0) throw new RangeError("total must be > 0");
  const neededNet = (targetPct / 100) * total;
  const denom = 1 - (4 * expectedErrorRate) / 3;
  if (denom <= 0) return { feasible: false, neededNet: Math.round(neededNet * 100) / 100, total };
  const minAttempted = Math.ceil(neededNet / denom);
  if (minAttempted > total) return { feasible: false, neededNet: Math.round(neededNet * 100) / 100, total };
  const wrong = Math.round(minAttempted * expectedErrorRate);
  const right = Math.min(total, Math.ceil(neededNet + wrong / 3));
  const blank = Math.max(0, total - right - wrong);
  return { feasible: true, neededNet: Math.round(neededNet * 100) / 100, right, wrong, blank, resultingPct: percentFromCounts(right, wrong, total) };
}

if (import.meta.url === `file://${process.argv[1]}` || process.argv[1]?.endsWith("rank1406.mjs")) {
  const [l, m, s] = process.argv.slice(2).map(Number);
  if ([l, m, s].every(Number.isFinite)) {
    console.log("Weighted Average (Set 1277 - 1406):", weightedAverage1406({ language: l, math: m, specialty: s }) + "%");
    console.log("Compare against 1,982 real scorecards: https://kunkurcomputer.ir/report-cards");
  }
}
