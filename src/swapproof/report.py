"""Build the canonical scorecard artefacts from the frozen answer files.

Writes results/scorecard.json and docs/data.json (identical content; the
demo reads the /docs copy). Every number is computed by
swapproof.score.score_answers from answers/*.json — nothing is hard-coded.

Routed cost: the harness prices a system with one rate card, but `routed`
pays frontier rates only on escalated records. This module therefore
overrides routed's avg_cost_usd with a per-record computation (escalated ->
frontier pricing, otherwise open pricing, both from models.json) and flags
it as cost_method="per_record_blended". All other routed metrics come
straight from the harness.

Run: python -m swapproof.report
"""
import json
from collections import Counter
from pathlib import Path

from .eval_gen import QUESTIONS
from .score import score_answers

ROOT = Path(__file__).resolve().parents[2]
SYSTEMS = ("frontier_naive", "frontier_tuned", "open_tuned", "open_b_tuned", "routed")


def per_record_cost(records, models):
    frontier = models["systems"]["frontier_tuned"]["pricing"]
    openp = models["systems"]["open_tuned"]["pricing"]
    total = 0.0
    for r in records:
        p = frontier if r.get("escalated") else openp
        total += (r["input_tokens"] / 1_000_000) * p["input_per_1m"]
        total += (r["output_tokens"] / 1_000_000) * p["output_per_1m"]
    return total / len(records) if records else 0.0


def build() -> dict:
    models = json.loads((ROOT / "models.json").read_text())
    corpus_hash = (ROOT / "data" / "corpus_hash.txt").read_text().strip()
    results = {}
    for system in SYSTEMS:
        payload = json.loads((ROOT / "answers" / f"{system}.json").read_text())
        pricing = models["systems"][system]["pricing"]
        scored = score_answers(QUESTIONS, payload["records"], pricing)
        scored["cost_method"] = "harness_single_rate_card"
        if system == "routed":
            scored["overall"]["avg_cost_usd"] = per_record_cost(payload["records"], models)
            scored["cost_method"] = "per_record_blended (escalated=frontier rates, else open rates)"
        scored["label"] = models["systems"][system]["label"]
        scored["model"] = models["systems"][system]["model"]
        results[system] = scored
    return {
        "synthetic": True,
        "simulated_systems": True,
        "honesty": "All systems are deterministic rule-based SIMULATORS, not live model API runs. All metrics are real outputs of the scoring harness run over the frozen simulated answer files.",
        "corpus_sha256": corpus_hash,
        "n_questions": len(QUESTIONS),
        "per_class_n": dict(Counter(q["class"] for q in QUESTIONS)),
        "gold_calibrated_n": sum(1 for q in QUESTIONS if q["gold_calibrated"]),
        "systems": results,
        "swap": models["swap"],
    }


def main() -> None:
    doc = build()
    (ROOT / "results").mkdir(exist_ok=True)
    text = json.dumps(doc, indent=2, sort_keys=True) + "\n"
    (ROOT / "results" / "scorecard.json").write_text(text)
    (ROOT / "docs" / "data.json").write_text(text)
    for name, s in doc["systems"].items():
        o = s["overall"]
        print(f"{name}: correctness {o['correctness']:.4f} support {o['source_support']:.4f} "
              f"leaks {o['permission_leaks']} abstF1 {o['abstention']['f1']:.4f} "
              f"verdict {o['verdict_accuracy']:.4f} cost ${o['avg_cost_usd']:.4f} lat {o['avg_latency_ms']:.0f}ms")


if __name__ == "__main__":
    main()
