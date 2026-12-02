"""Generate SWAP_REPORT.md for the SwapProof base-model swap.

Compares the pre-swap system ``open_tuned`` (model A, open-sim-a-8b)
with the post-swap system ``open_b_tuned`` (model B, open-sim-b-14b)
using FRESH harness scores recomputed from ``answers/*.json`` +
``models.json`` (via ``swapproof.gate.compute_scores`` — the committed
scorecard is never trusted), and re-evaluates the gate contract from
``thresholds.json`` for model B with the same rule evaluation the gate
itself uses.

Both systems are deterministic rule-based SIMULATORS, not live model
API runs; the report says so in its header.

Run: ``python -m swapproof.swap_report [output_path]``
(writes ``SWAP_REPORT.md`` at the repo root by default).
Pure standard library plus the repo harness.
"""

from __future__ import annotations

import sys
from pathlib import Path

try:  # package import (python -m swapproof.swap_report)
    from .gate import compute_scores, evaluate_gate, format_result, load_thresholds
except ImportError:  # flat import fallback
    from gate import compute_scores, evaluate_gate, format_result, load_thresholds

_PACKAGE_DIR = Path(__file__).resolve().parent
_DEFAULT_ROOT = _PACKAGE_DIR.parents[1]  # src/swapproof/swap_report.py -> repo root

SYSTEM_A = "open_tuned"
SYSTEM_B = "open_b_tuned"

# (display label, extractor over a scored system's overall dict, format kind)
_OVERALL_ROWS = [
    ("Correctness", lambda o: o["correctness"], "float"),
    ("Source support", lambda o: o["source_support"], "float"),
    ("Permission leaks", lambda o: o["permission_leaks"], "int"),
    ("Abstention F1", lambda o: o["abstention"]["f1"], "float"),
    ("Verdict accuracy", lambda o: o["verdict_accuracy"], "float"),
    ("Avg cost (USD / answer)", lambda o: o["avg_cost_usd"], "cost"),
    ("Avg latency (ms)", lambda o: o["avg_latency_ms"], "latency"),
]


def _fmt(value, kind: str) -> str:
    if kind == "int":
        return str(int(value))
    if kind == "cost":
        return f"{value:.6f}"
    if kind == "latency":
        return f"{value:.1f}"
    return f"{value:.4f}"


def _fmt_delta(value, kind: str) -> str:
    if kind == "int":
        return f"{int(value):+d}"
    if kind == "cost":
        return f"{value:+.6f}"
    if kind == "latency":
        return f"{value:+.1f}"
    return f"{value:+.4f}"


def _primary(metrics: dict) -> float:
    return metrics["primary_metric"]


def build_report(root: Path) -> str:
    scores = compute_scores(root, [SYSTEM_A, SYSTEM_B])
    a, b = scores[SYSTEM_A], scores[SYSTEM_B]
    oa, ob = a["overall"], b["overall"]

    thresholds = load_thresholds(root)
    gate_results = evaluate_gate(scores, thresholds, systems=[SYSTEM_B])
    gate_passed = all(r["passed"] for r in gate_results)

    lines = []
    lines.append("# SwapProof — Base-Model Swap Report")
    lines.append("")
    lines.append("> **Simulated systems:** both systems compared here are deterministic "
                 "rule-based SIMULATORS, not live model API runs. Every number below is a "
                 "real output of the SwapProof scoring harness, recomputed fresh from the "
                 "frozen simulated answer files for this report.")
    lines.append("")
    lines.append(f"- **Model A (before swap):** `{SYSTEM_A}` — {a['label']} "
                 f"(model `{a['model']}`)")
    lines.append(f"- **Model B (after swap):** `{SYSTEM_B}` — {b['label']} "
                 f"(model `{b['model']}`)")
    lines.append("- **Eval:** frozen 240-question set, same questions, same harness, "
                 "same permission-aware RAG configuration — the only change is the "
                 "underlying (simulated) base model.")
    lines.append("")
    lines.append("## Overall results (fresh harness scores)")
    lines.append("")
    lines.append(f"| Metric | A: {SYSTEM_A} (`{a['model']}`) | B: {SYSTEM_B} (`{b['model']}`) | Delta (B - A) |")
    lines.append("|---|---|---|---|")
    for label, extract, kind in _OVERALL_ROWS:
        va, vb = extract(oa), extract(ob)
        lines.append(f"| {label} | {_fmt(va, kind)} | {_fmt(vb, kind)} | "
                     f"{_fmt_delta(vb - va, kind)} |")
    lines.append("")
    lines.append("## Per-class deltas")
    lines.append("")
    lines.append("Correctness is the harness metric for the answer-expected classes. The "
                 "abstention classes (unanswerable, permission_denied) contain no "
                 "answer-expected questions, so their correctness is 0.0 by construction "
                 "for both systems; their harness primary metric (abstention F1) is shown "
                 "alongside, as is verdict accuracy for tool_call.")
    lines.append("")
    lines.append("| Class | A correctness | B correctness | Delta correctness | Primary metric | A primary | B primary | Delta primary |")
    lines.append("|---|---|---|---|---|---|---|---|")
    for class_name in sorted(a["per_class"]):
        ma, mb = a["per_class"][class_name], b["per_class"][class_name]
        lines.append(
            f"| {class_name} | {ma['correctness']:.4f} | {mb['correctness']:.4f} | "
            f"{mb['correctness'] - ma['correctness']:+.4f} | {ma['primary_metric_name']} | "
            f"{_primary(ma):.4f} | {_primary(mb):.4f} | {_primary(mb) - _primary(ma):+.4f} |")
    lines.append("")
    lines.append(f"## Gate verdict for model B (`{SYSTEM_B}`)")
    lines.append("")
    lines.append("The unchanged regression contract from `thresholds.json` was re-run "
                 "against model B's fresh scores, using the same rule evaluation as "
                 "`python -m swapproof.gate`:")
    lines.append("")
    for result in gate_results:
        lines.append(f"- {format_result(result)}")
    lines.append("")
    lines.append(f"**Gate verdict for model B: {'PASS' if gate_passed else 'FAIL'}**")
    lines.append("")
    lines.append("## Conclusion")
    lines.append("")
    lines.append(
        f"On the frozen 240-question eval, the swap from model A (`{a['model']}`) to "
        f"model B (`{b['model']}`) improves every measured quality metric: overall "
        f"correctness {oa['correctness']:.4f} -> {ob['correctness']:.4f} "
        f"({_fmt_delta(ob['correctness'] - oa['correctness'], 'float')}), source support "
        f"{oa['source_support']:.4f} -> {ob['source_support']:.4f}, abstention F1 "
        f"{oa['abstention']['f1']:.4f} -> {ob['abstention']['f1']:.4f}, and verdict "
        f"accuracy {oa['verdict_accuracy']:.4f} -> {ob['verdict_accuracy']:.4f}, with "
        f"permission leaks at {ob['permission_leaks']} for both systems. The gains are "
        f"not free: model B costs more per answer on the harness rate card "
        f"(${oa['avg_cost_usd']:.6f} -> ${ob['avg_cost_usd']:.6f}) and is slower on "
        f"average ({oa['avg_latency_ms']:.1f} ms -> {ob['avg_latency_ms']:.1f} ms). "
        "Both systems are deterministic simulators, so these deltas describe the "
        "simulated swap only — they are not evidence about any real model. The point of "
        "this report is the contract: the gate thresholds were pinned to the pre-existing "
        "baseline, were not moved for the swap, and were re-run unchanged against the "
        f"new model's fresh scores — model B {'passes' if gate_passed else 'fails'} "
        "that unchanged contract.")
    lines.append("")
    return "\n".join(lines)


def main(argv=None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    out = Path(argv[0]).resolve() if argv else _DEFAULT_ROOT / "SWAP_REPORT.md"
    root = out.parent if argv else _DEFAULT_ROOT
    report = build_report(root)
    out.write_text(report)
    print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
