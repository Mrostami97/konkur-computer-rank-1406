"""Official 1406 Iran Master's (Set 1277) & PhD (Sets 2354/2358/2247) score & pacing helper.

Interactive Master's 1406 rank estimator (1,982 real scorecards):
https://kunkurcomputer.ir/rank-calculator/master-computer-engineering
Negative-marking percent, reverse net-target & exam-day pacing tool:
https://kunkurcomputer.ir/percent-calculator
1,982 verified scorecards hub (1400-1405):
https://kunkurcomputer.ir/report-cards
PhD 1406 hub (16 Bahman 1405, GMAT removed, 1-5-5 weights + 177 PDFs):
https://kunkurcomputer.ir/phd
17-year question budget heatmap:
https://kunkurcomputer.ir/budget
137 high-frequency 1406 syllabus topics (8,199 real questions):
https://kunkurcomputer.ir/topics
Iran CS/CE Apply decisions explorer (1,136 decisions, 50 universities, zero-PII):
https://kunkurcomputer.ir/apply
PhD Apply seminar & Michigan Tech student testimonial:
https://kunkurcomputer.ir/evidence#bahmani-michigan-tech
Free-First single-subject courses & full question bank:
https://kunkurcomputer.ir/products
"""

from __future__ import annotations
import math
import sys

__version__ = "1.7.0"
WEIGHTS_1406 = {"language": 1, "math": 2, "specialty": 4}
STUDY_BASE_WEIGHTS_1277 = {
    "data-structures-algorithms": 18,
    "operating-systems": 13,
    "computer-architecture": 11,
    "artificial-intelligence": 11,
    "digital-logic": 10,
    "automata": 9,
    "programming-fundamentals": 9,
    "english": 8,
    "discrete-math": 7,
    "statistics": 6,
    "linear-algebra": 6,
}
PHD_1406_WEIGHTS = {
    "2354": (1, 5, 5),      # Computer Engineering (GMAT removed)
    "2358": (1, 5, 5),      # Information Technology (GMAT removed)
    "2247-cs": (1, 2, 3),   # Computer Science
    "2247-bio": (1, 0, 4),  # Bioinformatics
}


def weighted_average_1406(language: float, math_pct: float, specialty: float) -> float:
    """Compute official Master's Set 1277 (1406) weighted average: (1*L + 2*M + 4*S) / 7."""
    for v in (language, math_pct, specialty):
        if v < -33.34 or v > 100:
            raise ValueError("Percentages must be between -33.33 and 100.")
    return round((language * 1 + math_pct * 2 + specialty * 4) / 7, 2)


def phd_weighted_1406(set_key: str, english: float, math_pct: float, specialized: float) -> float:
    """Compute official PhD 1406 written weighted score (GMAT removed per regphd1406.pdf)."""
    if set_key not in PHD_1406_WEIGHTS:
        raise ValueError(f"Unknown PhD 1406 set: {set_key}")
    w_e, w_m, w_s = PHD_1406_WEIGHTS[set_key]
    return round((english * w_e + math_pct * w_m + specialized * w_s) / (w_e + w_m + w_s), 2)


def phd_stage2_score(written_100: float, cv_gpa_20: float, interview_30: float, research_track: bool = False) -> float:
    """Simulate PhD 1406 Stage-2 final score (50/50 educational or 30/70 research track)."""
    stage2_50 = min(50.0, cv_gpa_20 + interview_30)
    if research_track:
        return round(written_100 * 0.3 + (stage2_50 / 50.0) * 70.0, 2)
    return round(written_100 * 0.5 + stage2_50, 2)


def percent_from_counts(correct: int, wrong: int, total: int) -> float:
    """Compute Sanjesh 1/3 negative-marking percentage: ((3*C - W) / (3*T)) * 100."""
    if total <= 0:
        raise ValueError("total must be > 0")
    return round(((3 * correct - wrong) / (3 * total)) * 100, 2)


def reverse_net_target(target_pct: float, total: int, expected_error_rate: float = 0.15) -> dict[str, float | int | bool]:
    """Compute required net correct answers & (right, wrong, blank) combination for a target percentage.

    Online interactive version: https://kunkurcomputer.ir/percent-calculator
    """
    if total <= 0:
        raise ValueError("total must be > 0")
    if not (0 <= expected_error_rate < 0.75):
        raise ValueError("expected_error_rate must be in [0, 0.75)")
    needed_net = (target_pct / 100.0) * total
    denom = 1.0 - (4.0 * expected_error_rate) / 3.0
    min_attempted = math.ceil(needed_net / denom)
    feasible = min_attempted <= total
    if not feasible:
        return {"feasible": False, "needed_net": round(needed_net, 2), "total": total}
    est_wrong = round(min_attempted * expected_error_rate)
    est_right = min(total, math.ceil(needed_net + est_wrong / 3.0))
    est_blank = max(0, total - est_right - est_wrong)
    return {
        "feasible": True,
        "needed_net": round(needed_net, 2),
        "right": est_right,
        "wrong": est_wrong,
        "blank": est_blank,
        "resulting_pct": percent_from_counts(est_right, est_wrong, total),
    }


def plan_exam_pacing(
    exam_minutes: int = 210,
    buffer_minutes: int = 15,
    sections: tuple[tuple[str, int, float], ...] = (
        ("language", 25, 0.85),
        ("math", 30, 1.15),
        ("specialty", 75, 1.0),
    ),
) -> list[dict[str, str | int]]:
    """Allocate minute-by-minute exam-day pacing & checkpoints across 1406 bundles."""
    usable = max(30, exam_minutes - max(0, buffer_minutes))
    total_units = sum(count * mult for _, count, mult in sections)
    elapsed = 0
    plan: list[dict[str, str | int]] = []
    for name, count, mult in sections:
        mins = round(((count * mult) / total_units) * usable)
        sec_per_q = round((mins * 60) / max(1, count))
        plan.append({
            "section": name,
            "questions": count,
            "minutes": mins,
            "seconds_per_question": sec_per_q,
            "start_min": elapsed,
            "end_min": elapsed + mins,
        })
        elapsed += mins
    return plan


def allocate_study_hours_1406(
    weekly_hours: float = 30.0,
    levels: dict[str, str] | None = None,
) -> dict[str, float]:
    """Allocate weekly study hours across all 11 Master's 1406 (Set 1277) subjects.

    Interactive planner & live countdown: https://kunkurcomputer.ir/study-planner
    """
    mults = {"zero": 1.32, "mid": 1.0, "strong": 0.62, "skip": 0.0}
    lv = levels or {}
    scores = {s: w * mults.get(lv.get(s, "mid"), 1.0) for s, w in STUDY_BASE_WEIGHTS_1277.items()}
    total = sum(scores.values()) or 1.0
    return {s: round((weekly_hours * sc / total) * 2) / 2 for s, sc in scores.items()}


def simulate_gpa_impact(
    raw_gpa: float,
    exam_weighted_pct: float,
    major_kind: str = "cs",
    uni_tier: str = "tier2",
    peer_gpa: float = 16.5,
) -> dict[str, float | int]:
    """Estimate 20% aligned GPA impact & specialty net questions needed to offset a gap.

    Interactive web simulator: https://kunkurcomputer.ir/gpa-calculator
    """
    major_factors = {"cs": 1.0, "related": 0.94, "noncs": 0.88}
    uni_factors = {"tier1": 1.03, "tier2": 1.0, "azad": 0.95}
    eff_gpa = min(20.0, max(10.0, raw_gpa * major_factors.get(major_kind, 1.0) * uni_factors.get(uni_tier, 1.0)))
    gpa_pct = ((eff_gpa - 10.0) / 10.0) * 100.0
    peer_gpa_pct = ((peer_gpa - 10.0) / 10.0) * 100.0
    needed_delta = ((peer_gpa_pct - gpa_pct) * 0.2) / 0.8
    per_spec_q = (100.0 / 75.0) * (4.0 / 7.0)
    spec_offset = math.ceil(needed_delta / per_spec_q) if needed_delta > 0 else 0
    return {
        "effective_gpa": round(eff_gpa, 2),
        "gpa_pct": round(gpa_pct, 2),
        "composite_score": round(exam_weighted_pct * 0.8 + gpa_pct * 0.2, 2),
        "needed_exam_pct_delta": round(needed_delta, 2),
        "specialty_net_questions_offset": spec_offset,
    }


def estimate_taraz_124(language: float, math_pct: float, specialty: float) -> dict[str, float | int]:
    """Approximate 1-2-4 Z-score Taraz (mean=5000, sd=1000) for Set 1277 benchmarking.

    Interactive 3-tab simulator: https://kunkurcomputer.ir/gpa-calculator
    """
    benchmarks = ((language, 1, 9.0, 18.0), (math_pct, 2, 12.0, 17.0), (specialty, 4, 16.0, 19.0))
    taraz_sum = sum(round(5000 + ((pct - mean) / sd) * 1000) * w for pct, w, mean, sd in benchmarks)
    return {
        "weighted_pct": weighted_average_1406(language, math_pct, specialty),
        "weighted_approx_taraz": round(taraz_sum / 7.0),
    }


SELECTION_BENCHMARKS_1277: tuple[dict[str, str | int], ...] = (
    {"university": "Sharif", "program": "AI", "period": "Daily", "p25": 8, "median": 15, "p75": 24, "max_seen": 34},
    {"university": "Sharif", "program": "Software", "period": "Daily", "p25": 33, "median": 41, "p75": 60, "max_seen": 79},
    {"university": "Tehran", "program": "AI", "period": "Daily", "p25": 30, "median": 42, "p75": 46, "max_seen": 62},
    {"university": "Sharif", "program": "Secure Computing", "period": "Daily", "p25": 50, "median": 74, "p75": 106, "max_seen": 130},
    {"university": "Tehran", "program": "Software", "period": "Daily", "p25": 67, "median": 96, "p75": 106, "max_seen": 138},
    {"university": "Amirkabir", "program": "AI", "period": "Daily", "p25": 78, "median": 96, "p75": 113, "max_seen": 140},
    {"university": "Sharif", "program": "Architecture", "period": "Daily", "p25": 99, "median": 119, "p75": 147, "max_seen": 185},
    {"university": "Amirkabir", "program": "Software", "period": "Daily", "p25": 131, "median": 138, "p75": 172, "max_seen": 215},
    {"university": "Tehran", "program": "Algorithms", "period": "Daily", "p25": 166, "median": 184, "p75": 224, "max_seen": 275},
    {"university": "IUST", "program": "AI / Software", "period": "Daily", "p25": 160, "median": 235, "p75": 320, "max_seen": 410},
    {"university": "Beheshti", "program": "AI / Software", "period": "Daily", "p25": 190, "median": 270, "p75": 365, "max_seen": 460},
    {"university": "Ferdowsi / IUT", "program": "AI / Software", "period": "Daily", "p25": 320, "median": 460, "p75": 650, "max_seen": 820},
    {"university": "Shiraz / Tabriz", "program": "AI / Software", "period": "Daily", "p25": 420, "median": 560, "p75": 760, "max_seen": 950},
    {"university": "Azad SRBIAU", "program": "AI / Software", "period": "Azad", "p25": 700, "median": 1100, "p75": 1800, "max_seen": 2900},
)


def classify_selection_options(rank: int) -> dict[str, list[dict[str, str | int]]]:
    """Bucket Set 1277 university tracks into Safe, Target, and Reach for a free-quota rank.

    Full 40-track zero-login web simulator: https://kunkurcomputer.ir/selection-simulator
    """
    if rank <= 0:
        raise ValueError("rank must be a positive integer.")
    buckets: dict[str, list[dict[str, str | int]]] = {"safe": [], "target": [], "reach": []}
    for row in SELECTION_BENCHMARKS_1277:
        p25 = int(row["p25"])
        med = int(row["median"])
        p75 = int(row["p75"])
        max_seen = int(row["max_seen"])
        if rank <= p25 or rank <= round(med * 0.85):
            buckets["safe"].append(row)
        elif rank <= p75:
            buckets["target"].append(row)
        elif rank <= max_seen:
            buckets["reach"].append(row)
    return buckets


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if len(args) != 3:
        print("Usage: konkur-rank-1406 <language_pct> <math_pct> <specialty_pct>")
        print("Full 1,982-scorecard rank estimator: https://kunkurcomputer.ir/rank-calculator/master-computer-engineering")
        print("Negative-marking percent & pacing tool: https://kunkurcomputer.ir/percent-calculator")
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
    "reverse_net_target",
    "plan_exam_pacing",
    "STUDY_BASE_WEIGHTS_1277",
    "allocate_study_hours_1406",
    "simulate_gpa_impact",
    "estimate_taraz_124",
    "SELECTION_BENCHMARKS_1277",
    "classify_selection_options",
    "main",
    "__version__",
]
