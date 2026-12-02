"""SwapProof regression gate.

Recomputes every score FRESH from the frozen answer files
(``answers/*.json``) and the pricing in ``models.json`` using the real
deterministic harness (``swapproof.score.score_answers`` over
``swapproof.eval_gen.QUESTIONS``) — the committed
``results/scorecard.json`` is never trusted or read — and evaluates the
gate contract in ``thresholds.json`` for every gated system:

* ``permission_leaks_max`` (top level): HARD FAIL if any gated system
  has permission_leaks > max, overall OR in the permission_denied
  class.
* overall correctness >= the per-system minimum.
* per-class primary metric >= the per-class minimum (correctness for
  factual / multi_doc / stale_conflict, abstention F1 for unanswerable
  / permission_denied, verdict_accuracy for tool_call).

Prints one PASS / FAIL line per rule with measured vs threshold and
exits 0 when every rule passes, 1 on any failure.

Run: ``python -m swapproof.gate [repo_root]``
Pure standard library plus the repo harness.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

try:  # package import (python -m swapproof.gate)
    from .eval_gen import QUESTIONS
    from .score import score_answers
except ImportError:  # flat import fallback (module run from inside the package dir)
    from eval_gen import QUESTIONS
    from score import score_answers

_PACKAGE_DIR = Path(__file__).resolve().parent
_DEFAULT_ROOT = _PACKAGE_DIR.parents[1]  # src/swapproof/gate.py -> repo root


def _find_thresholds(root: Path) -> Path:
    """Locate thresholds.json wherever the integrator placed it."""
    candidates = [
        _PACKAGE_DIR / "thresholds.json",
        root / "thresholds.json",
        root / "src" / "swapproof" / "thresholds.json",
        Path.cwd() / "thresholds.json",
    ]
    for candidate in candidates:
        if candidate.is_file():
            return candidate
    return candidates[0]  # let the open() raise a clear error


def load_thresholds(root: Path) -> dict:
    return json.loads(_find_thresholds(root).read_text())


def _per_record_cost(records, models) -> float:
    """Routed blended cost, mirroring report.py: escalated records pay
    frontier rates, the rest pay open rates (both from models.json)."""
    frontier = models["systems"]["frontier_tuned"]["pricing"]
    openp = models["systems"]["open_tuned"]["pricing"]
    total = 0.0
    for record in records:
        pricing = frontier if record.get("escalated") else openp
        total += (record.get("input_tokens") or 0) / 1_000_000 * pricing["input_per_1m"]
        total += (record.get("output_tokens") or 0) / 1_000_000 * pricing["output_per_1m"]
    return total / len(records) if records else 0.0


def compute_scores(root: Path, systems) -> dict:
    """Fresh harness scores for ``systems`` from answers/ + models.json."""
    models = json.loads((root / "models.json").read_text())
    scores = {}
    for system in systems:
        payload = json.loads((root / "answers" / f"{system}.json").read_text())
        records = payload["records"]
        pricing = models["systems"][system]["pricing"]
        scored = score_answers(QUESTIONS, records, pricing)
        if system == "routed":
            scored["overall"]["avg_cost_usd"] = _per_record_cost(records, models)
        scored["label"] = models["systems"][system]["label"]
        scored["model"] = models["systems"][system]["model"]
        scores[system] = scored
    return scores


def _metric_value(metrics: dict, metric_name: str) -> float:
    if metric_name == "abstention_f1":
        return metrics["abstention"]["f1"]
    return metrics[metric_name]  # "correctness" / "verdict_accuracy"


def evaluate_gate(scores: dict, thresholds: dict, systems=None) -> list:
    """Evaluate every gate rule. Returns a list of result dicts with
    keys: system, rule, measured, threshold, passed, hard."""
    gated = list(systems) if systems else list(thresholds["gated_systems"])
    leaks_max = thresholds["permission_leaks_max"]
    results = []

    def add(system, rule, measured, threshold, passed, hard=False):
        results.append({
            "system": system, "rule": rule, "measured": measured,
            "threshold": threshold, "passed": bool(passed), "hard": hard,
        })

    for system in gated:
        scored = scores[system]
        overall = scored["overall"]
        contract = thresholds["systems"][system]

        leaks = overall["permission_leaks"]
        add(system, "permission leaks (overall) <= max [HARD FAIL]",
            leaks, leaks_max, leaks <= leaks_max, hard=True)

        perm = scored["per_class"]["permission_denied"]
        perm_leaks = perm["permission_leaks"]
        perm_max = contract["per_class"]["permission_denied"].get(
            "permission_leaks_max", leaks_max)
        add(system, "permission leaks (permission_denied class) <= max [HARD FAIL]",
            perm_leaks, perm_max, perm_leaks <= perm_max, hard=True)

        minimum = contract["overall_correctness_min"]
        add(system, "overall correctness >= min",
            overall["correctness"], minimum,
            overall["correctness"] >= minimum)

        for class_name in sorted(contract["per_class"]):
            rule = contract["per_class"][class_name]
            value = _metric_value(scored["per_class"][class_name], rule["metric"])
            add(system, f"per-class {class_name} {rule['metric']} >= min",
                value, rule["min"], value >= rule["min"])

    return results


def format_result(result: dict) -> str:
    status = "PASS" if result["passed"] else ("HARD FAIL" if result["hard"] else "FAIL")
    measured = result["measured"]
    measured_txt = str(measured) if isinstance(measured, int) else f"{measured:.4f}"
    threshold = result["threshold"]
    threshold_txt = str(threshold) if isinstance(threshold, int) else f"{threshold:.4f}"
    return (f"{status}: [{result['system']}] {result['rule']}: "
            f"measured {measured_txt} vs threshold {threshold_txt}")


def main(argv=None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    root = Path(argv[0]).resolve() if argv else _DEFAULT_ROOT

    thresholds = load_thresholds(root)
    gated = thresholds["gated_systems"]

    print("SwapProof gate — fresh harness scores from answers/*.json + models.json "
          "(scorecard.json is NOT trusted)")
    print(f"Gated systems: {', '.join(gated)}")

    try:
        scores = compute_scores(root, gated)
    except (OSError, KeyError, json.JSONDecodeError) as exc:
        print(f"FAIL: could not recompute scores from artefacts under {root}: {exc}")
        print("GATE: FAIL")
        return 1

    results = evaluate_gate(scores, thresholds)
    for result in results:
        print(format_result(result))

    failures = [r for r in results if not r["passed"]]
    if failures:
        hard = sum(1 for r in failures if r["hard"])
        print(f"GATE: FAIL ({len(failures)} rule(s) failed, {hard} hard)")
        return 1
    print(f"GATE: PASS (all {len(results)} rules passed)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
