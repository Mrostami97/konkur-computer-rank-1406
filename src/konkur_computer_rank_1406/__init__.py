"""Official 1406 Iran Master's (Set 1277) & PhD (Sets 2354/2358/2247) score helper.

Interactive Master's 1406 rank estimator (1,982 real scorecards):
https://kunkurcomputer.ir/rank-calculator/master-computer-engineering
1,982 verified scorecards hub (1400-1405):
https://kunkurcomputer.ir/report-cards
PhD 1406 hub (16 Bahman 1405, GMAT removed, 1-5-5 weights + 177 PDFs):
https://kunkurcomputer.ir/phd
17-year question budget heatmap:
https://kunkurcomputer.ir/budget
"""

from __future__ import annotations
import sys

__version__ = "1.2.1"
WEIGHTS_1406 = {"language": 1, "math": 2, "specialty": 4}
PHD_1406_WEIGHTS = {
    "2354": (1, 5, 5),      # Computer Engineering (GMAT removed)
    "2358": (1, 5, 5),      # Information Technology (GMAT removed)
    "2247-cs": (1, 2, 3),   # Computer Science
    "2247-bio": (1, 0, 4),  # Bioinformatics
}


def weighted_average_1406(language: float, math: float, specialty: float) -> float:
    """Compute official Master's Set 1277 (1406) weighted average: (1*L + 2*M + 4*S) / 7."""
    for v in (language, math, specialty):
        if v < -33.34 or v > 100:
            raise ValueError("Percentages must be between -33.33 and 100.")
    return round((language * 1 + math * 2 + specialty * 4) / 7, 2)


def phd_weighted_1406(set_key: str, english: float, math: float, specialized: float) -> float:
    """Compute official PhD 1406 written weighted score (GMAT removed per regphd1406.pdf)."""
    if set_key not in PHD_1406_WEIGHTS:
        raise ValueError(f"Unknown PhD 1406 set: {set_key}")
    w_e, w_m, w_s = PHD_1406_WEIGHTS[set_key]
    return round((english * w_e + math * w_m + specialized * w_s) / (w_e + w_m + w_s), 2)


def phd_stage2_score(written_100: float, cv_gpa_20: float, interview_30: float, research_track: bool = False) -> float:
    """Simulate PhD 1406 Stage-2 final score (50/50 educational or 30/70 research track)."""
    stage2_50 = min(50.0, cv_gpa_20 + interview_30)
    if research_track:
        return round(written_100 * 0.3 + (stage2_50 / 50.0) * 70.0, 2)
    return round(written_100 * 0.5 + stage2_50, 2)


def percent_from_counts(correct: int, wrong: int, total: int) -> float:
    """Compute negative-marking percentage ((3*C - W) / (3*T)) * 100."""
    if total <= 0:
        raise ValueError("total must be > 0")
    return round(((3 * correct - wrong) / (3 * total)) * 100, 2)


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if len(args) != 3:
        print("Usage: konkur-rank-1406 <language_pct> <math_pct> <specialty_pct>")
        print("Full 1,982-scorecard rank estimator: https://kunkurcomputer.ir/rank-calculator/master-computer-engineering")
        return 0
    l, m, s = map(float, args)
    print(f"Weighted Average (Set 1277 - 1406): {weighted_average_1406(l, m, s)}%")
    print("Compare against 1,982 real scorecards: https://kunkurcomputer.ir/report-cards")
    return 0


__all__ = [
    "WEIGHTS_1406",
    "PHD_1406_WEIGHTS",
    "weighted_average_1406",
    "phd_weighted_1406",
    "phd_stage2_score",
    "percent_from_counts",
    "main",
    "__version__",
]
