"""Build the frozen data artefacts from the corpus data module.

Emits data/corpus.json (the frozen corpus) and data/corpus_hash.txt
(SHA-256 of corpus.json). Run: python -m swapproof.build_data
"""
import hashlib
import json
from pathlib import Path

from .corpus_data import DOCS, MULTI_DOC_COMBOS, STALE_PAIRS
from .eval_gen import QUESTIONS

ROOT = Path(__file__).resolve().parents[2]


def build_corpus() -> dict:
    return {
        "synthetic": True,
        "company": "Meridian Lane Logistics",
        "product": "LaneDesk",
        "note": "All documents, facts and values in this corpus are SYNTHETIC, written for this eval harness. No real company data.",
        "docs": DOCS,
        "stale_pairs": STALE_PAIRS,
        "multi_doc_combos": MULTI_DOC_COMBOS,
    }


def main() -> None:
    corpus = build_corpus()
    out = ROOT / "data" / "corpus.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(corpus, indent=2, sort_keys=True) + "\n"
    out.write_text(text)
    digest = hashlib.sha256(text.encode()).hexdigest()
    (ROOT / "data" / "corpus_hash.txt").write_text(digest + "\n")
    n_facts = sum(len(d["facts"]) for d in DOCS)
    print(f"corpus.json: {len(DOCS)} docs, {n_facts} facts, sha256 {digest[:16]}...")
    eval_out = ROOT / "data" / "eval_set.json"
    eval_doc = {
        "synthetic": True,
        "note": "All questions, gold answers and scenarios are SYNTHETIC, generated deterministically from the frozen synthetic corpus. The 52 gold_calibrated questions were hand-checked against the corpus (see GOLD_REVIEW.md).",
        "questions": QUESTIONS,
    }
    eval_out.write_text(json.dumps(eval_doc, indent=2, sort_keys=True) + "\n")
    from collections import Counter
    counts = Counter(q["class"] for q in QUESTIONS)
    print(f"eval_set.json: {len(QUESTIONS)} questions, per-class {dict(counts)}")


if __name__ == "__main__":
    main()
