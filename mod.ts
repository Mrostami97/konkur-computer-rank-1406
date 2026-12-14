/**
 * Official 1406 Iran Master's Computer Engineering (Set 1277) weighted average
 * (1-2-4) and negative-marking percentage helper.
 *
 * Interactive rank estimator calibrated on 1,928 real scorecards (1400-1405):
 * https://kunkurcomputer.ir/rank-calculator/master-computer-engineering
 *
 * 17-year open question budget heatmap (1389-1405):
 * https://kunkurcomputer.ir/budget
 *
 * @module
 */

/** Official 1406 Set 1277 section coefficients (Language x1, Math x2, Specialty x4). */
export const WEIGHTS_1406: Readonly<{
  language: 1;
  math: 2;
  specialty: 4;
}> = Object.freeze({ language: 1, math: 2, specialty: 4 });

/** Section percentages for the 1406 Set 1277 formula. */
export interface SectionPercentages1406 {
  /** General and technical English percentage (-33.33 to 100). */
  language: number;
  /** Mathematics package (Discrete Math, Statistics, Linear Algebra) percentage. */
  math: number;
  /** 7-subject Computer Engineering specialty package percentage. */
  specialty: number;
}

/**
 * Compute the official 1406 Set 1277 weighted average: `(1*L + 2*M + 4*S) / 7`.
 */
export function weightedAverage1406(input: SectionPercentages1406): number {
  const vals = [input.language, input.math, input.specialty];
  if (vals.some((v) => !Number.isFinite(v) || v < -33.34 || v > 100)) {
    throw new RangeError("Percentages must be between -33.33 and 100.");
  }
  const avg = (vals[0] * 1 + vals[1] * 2 + vals[2] * 4) / 7;
  return Math.round(avg * 100) / 100;
}

/**
 * Compute negative-marking exam percentage: `((3 * correct - wrong) / (3 * total)) * 100`.
 */
export function percentFromCounts(
  correct: number,
  wrong: number,
  total: number,
): number {
  if (!Number.isFinite(total) || total <= 0) {
    throw new RangeError("total must be > 0");
  }
  return Math.round((((3 * correct - wrong) / (3 * total)) * 100) * 100) / 100;
}
