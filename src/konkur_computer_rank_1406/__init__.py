"""Official 1406 Iran Master's Computer Engineering (Set 1277) weighted average helper.

Interactive rank estimator calibrated on 1,928 real scorecards (1400-1405):
https://kunkurcomputer.ir/rank-calculator/master-computer-engineering
17-year question budget heatmap:
https://kunkurcomputer.ir/budget
"""

from __future__ import annotations
import sys

__version__ = "1.1.0"
WEIGHTS_1406 = {"language": 1, "math": 2, "specialty": 4}


def weighted_average_1406(language: float, math: float, specialty: float) -> float:
    """Compute official Set 1277 (1406) weighted average: (1*L + 2*M + 4*S) / 7."""
    for v in (language, math, specialty):
        if v < -33.34 or v > 100:
            raise ValueError("Percentages must be between -33.33 and 100.")
    return round((language * 1 + math * 2 + specialty * 4) / 7, 2)


def percent_from_counts(correct: int, wrong: int, total: int) -> float:
    """Compute negative-marking percentage ((3*C - W) / (3*T)) * 100."""
    if total <= 0:
        raise ValueError("total must be > 0")
    return round(((3 * correct - wrong) / (3 * total)) * 100, 2)


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if len(args) != 3:
        print("Usage: konkur-rank-1406 <language_pct> <math_pct> <specialty_pct>")
        print("Full 1,928-scorecard rank estimator: https://kunkurcomputer.ir/rank-calculator/master-computer-engineering")
        return 0
    l, m, s = map(float, args)
    print(f"Weighted Average (Set 1277 - 1406): {weighted_average_1406(l, m, s)}%")
    print("Compare against 1,928 real scorecards: https://kunkurcomputer.ir/rank-calculator/master-computer-engineering")
    return 0


__all__ = ["WEIGHTS_1406", "weighted_average_1406", "percent_from_counts", "main", "__version__"]
