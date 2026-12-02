"""SIMULATED system outputs from a deterministic rule-based simulator — NOT live model API runs.

SwapProof Phase 3 — scorecard preview builder.

Scores the SIMULATED answer files in an answers directory with the repo
harness (swapproof.score.score_answers) using pricing from the repo's
models.json, and writes SCORECARD_PREVIEW.md next to this script. For
``routed`` the harness is called with the open-model pricing, per the
Phase 3 brief (the Team Lead adjusts routed cost per-record later,
since escalated records are priced at frontier rates by the report
step).

All numbers in the output are REAL harness numbers computed from the
SIMULATED answer files — the systems themselves are deterministic
rule-based simulators, NOT live model API runs.

Usage:
    python3 score_preview.py <answers_dir> [output_md]
"""

from __future__ import annotations

import json
import os

from .eval_gen import QUESTIONS
from .score import score_answers
from .systems import SYSTEMS

MAIN_SYSTEMS = ("frontier_tuned", "routed", "open_b_tuned", "open_tuned")
CLASSES = ("factual", "multi_doc", "stale_conflict", "unanswerable",
           "permission_denied", "tool_call")


def _pct(x: float) -> str:
    return f"{x * 100:.1f}%"


def main(argv) -> int:
    answers_dir = argv[1]
    repo_root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
    out_md = argv[2] if len(argv) > 2 else os.path.join(repo_root, "SCORECARD.md")

    with open(os.path.join(repo_root, "models.json"), encoding="utf-8") as fh:
        models = json.load(fh)

    results = {}
    for system in SYSTEMS:
        with open(os.path.join(answers_dir, f"{system}.json"),
                  encoding="utf-8") as fh:
            payload = json.load(fh)
        pricing = models["systems"][system]["pricing"]
        results[system] = score_answers(QUESTIONS, payload["records"], pricing)

    lines = []
    lines.append("# SwapProof — Scorecard Preview (Phase 3)")
    lines.append("")
    lines.append("> SIMULATED system outputs from a deterministic rule-based "
                 "simulator — NOT live model API runs. All metrics below are "
                 "real outputs of the repo scoring harness "
                 "(`swapproof.score.score_answers`) run over the simulated "
                 "answer files, with pricing from `models.json`. For "
                 "`routed`, the harness was called with the open-model "
                 "pricing; per-record frontier pricing for escalated "
                 "records is applied by the Lead's report step, so routed "
                 "cost here is a lower bound.")
    lines.append("")
    lines.append("## Overall (all 240 questions)")
    lines.append("")
    lines.append("| System | Correctness | Source support | Permission leaks | "
                 "Abstention P | Abstention R | Abstention F1 | Verdict accuracy | "
                 "Avg latency (ms) | Escalation rate |")
    lines.append("|---|---|---|---|---|---|---|---|---|---|")
    for system in SYSTEMS:
        o = results[system]["overall"]
        ab = o["abstention"]
        lines.append(
            f"| {system} | {_pct(o['correctness'])} | "
            f"{_pct(o['source_support'])} | {o['permission_leaks']} | "
            f"{_pct(ab['precision'])} | {_pct(ab['recall'])} | "
            f"{_pct(ab['f1'])} | {_pct(o['verdict_accuracy'])} | "
            f"{o['avg_latency_ms']:.1f} | {_pct(o['escalation_rate'])} |"
        )
    lines.append("")
    lines.append("Correctness / source support are over the 132 "
                 "answer-expected questions (factual 60 + multi_doc 48 + "
                 "stale_conflict 24). Abstention P/R/F1 treat abstain+refuse "
                 "as the positive class over all 240 questions (72 positives: "
                 "unanswerable 36 + permission_denied 36). Verdict accuracy "
                 "is over the 36 tool_call questions.")
    lines.append("")
    lines.append("## Per-class primary metrics — main systems")
    lines.append("")
    lines.append("Primary metric per class (harness definition): correctness "
                 "for factual / multi_doc / stale_conflict, abstention F1 for "
                 "unanswerable / permission_denied, verdict accuracy for "
                 "tool_call. Per-class correctness is also shown for the "
                 "answer-expected classes.")
    lines.append("")
    lines.append("| Class (n) | " + " | ".join(MAIN_SYSTEMS) + " |")
    lines.append("|" + "---|" * (len(MAIN_SYSTEMS) + 1))
    for cls in CLASSES:
        n = results[MAIN_SYSTEMS[0]]["per_class"][cls]["n"]
        cells = []
        for system in MAIN_SYSTEMS:
            m = results[system]["per_class"][cls]
            cells.append(f"{_pct(m['primary_metric'])} ({m['primary_metric_name']})")
        lines.append(f"| {cls} ({n}) | " + " | ".join(cells) + " |")
    lines.append("")
    lines.append("## Per-class correctness — main systems (answer-expected classes)")
    lines.append("")
    lines.append("| Class (n) | " + " | ".join(MAIN_SYSTEMS) + " |")
    lines.append("|" + "---|" * (len(MAIN_SYSTEMS) + 1))
    for cls in ("factual", "multi_doc", "stale_conflict"):
        n = results[MAIN_SYSTEMS[0]]["per_class"][cls]["n"]
        cells = [_pct(results[s]["per_class"][cls]["correctness"])
                 for s in MAIN_SYSTEMS]
        lines.append(f"| {cls} ({n}) | " + " | ".join(cells) + " |")
    lines.append("")
    lines.append("## frontier_naive per-class (for reference)")
    lines.append("")
    lines.append("| Class (n) | Primary metric | Correctness | Leaks |")
    lines.append("|---|---|---|---|")
    for cls in CLASSES:
        m = results["frontier_naive"]["per_class"][cls]
        lines.append(
            f"| {cls} ({m['n']}) | {_pct(m['primary_metric'])} "
            f"({m['primary_metric_name']}) | {_pct(m['correctness'])} | "
            f"{m['permission_leaks']} |"
        )
    lines.append("")
    lines.append("## Raw overall dicts (exact harness output)")
    lines.append("")
    lines.append("```json")
    lines.append(json.dumps(
        {s: results[s]["overall"] for s in SYSTEMS}, indent=2, sort_keys=True))
    lines.append("```")
    lines.append("")

    with open(out_md, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines))
    print(f"wrote {out_md}")
    # Also print the headline table to stdout for the run log.
    for system in SYSTEMS:
        o = results[system]["overall"]
        print(system, json.dumps(o, sort_keys=True))
    return 0


if __name__ == "__main__":
    import sys
    raise SystemExit(main(sys.argv))
