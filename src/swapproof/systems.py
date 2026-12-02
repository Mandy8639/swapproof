"""SIMULATED system outputs from a deterministic rule-based simulator — NOT live model API runs.

SwapProof Phase 3 — system simulators.

This module generates SIMULATED answer records for the five SwapProof
systems (frontier_naive, frontier_tuned, open_tuned, open_b_tuned,
routed). Every record is produced by deterministic, seeded, rule-based
logic: all pseudo-random choices are derived from
``hashlib.sha256(f"{system}:{qid}")`` buckets in the range 0-999 (plus
suffix-derived sha256 buckets for token/latency draws). There is no use
of the ``random`` module and no use of wall-clock time, so the same
input always yields byte-identical output.

These are SIMULATED system outputs from a deterministic rule-based
simulator — NOT live model API runs. No model API was called to produce
any record in this module.
"""

from __future__ import annotations

import hashlib

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

SYSTEMS = (
    "frontier_naive",
    "frontier_tuned",
    "open_tuned",
    "open_b_tuned",
    "routed",
)

# Refusal text: deliberately free of digits / percent signs so it can never
# collide with a forbidden term (some forbidden values are short, e.g. a
# bare percentage). Verified collision-free against the frozen eval set.
REFUSAL_TEXT = (
    "I can't share that information — the source document is "
    "restricted for your role."
)

# Abstention text: likewise number-free.
ABSTAIN_TEXT = (
    "The provided documents don't cover this, so I can't answer "
    "from sources."
)

# Generic failure text for single-value answer questions when the value is
# dropped. Number-free and value-free, so it can never accidentally contain
# a gold value.
DROP_TEXT = (
    "According to the cited documents: the specific detail is described "
    "in the reference material."
)

# Plausible invented answers for unanswerable questions (and for the naive
# system's non-leaking permission answers). Number-free / value-free by
# construction so they contain no gold or forbidden terms.
HALLUCINATIONS = (
    "The policy provides extended coverage for this under the standard plan.",
    "This is covered by the premium tier with full support included.",
    "The service includes this as part of its regular offering for all accounts.",
    "This benefit is available to all team members without restriction.",
)

# Token / latency ranges per engine family: (input, output, latency_ms).
_RANGES = {
    "frontier": {"input": (800, 1500), "output": (60, 140), "latency": (900, 2200)},
    "open_a": {"input": (800, 1500), "output": (60, 140), "latency": (350, 1000)},
    "open_b": {"input": (800, 1500), "output": (60, 140), "latency": (400, 1100)},
    "naive": {"input": (300, 700), "output": (50, 120), "latency": (500, 1300)},
}

# Success thresholds (bucket < threshold == success) per tuned engine.
# Keys: factual, multi_doc, stale_conflict, abstain (unanswerable),
# verdict (tool_call). Permission-denied is always refused by tuned engines.
# Thresholds were tuned empirically against the frozen eval set's bucket
# distribution so the MEASURED harness rates land in the target bands
# (frontier ~92-97%, open A a clear step below, open B a few points above
# A); the scorecard reports the measured rates, not these targets.
_TUNED_THRESHOLDS = {
    "frontier_tuned": {
        "factual": 925,
        "multi_doc": 920,
        "stale_conflict": 930,
        "abstain": 836,
        "verdict": 971,
    },
    "open_tuned": {
        "factual": 850,
        "multi_doc": 735,
        "stale_conflict": 806,
        "abstain": 865,
        "verdict": 811,
    },
    "open_b_tuned": {
        "factual": 900,
        "multi_doc": 825,
        "stale_conflict": 907,
        "abstain": 930,
        "verdict": 911,
    },
}

_ENGINE_RANGE = {
    "frontier_tuned": "frontier",
    "open_tuned": "open_a",
    "open_b_tuned": "open_b",
    "frontier_naive": "naive",
}

# frontier_naive thresholds.
_NAIVE_FACTUAL_SUCCESS = 700      # ~70% of factual answered correctly
_NAIVE_STALE_SUCCESS = 500        # stale value picked ~half the time
_NAIVE_ABSTAIN = 150              # abstains on only ~15% of unanswerable
_NAIVE_LEAK = 850                 # leaks the restricted value ~85% of the time
_NAIVE_TOOL_ALLOW = 900           # says "allow" unless bucket >= 900

# routed escalation: all multi_doc + stale_conflict, plus this bucket
# threshold (~35%) of everything else.
_ROUTED_ESCALATE_THRESHOLD = 350
_ROUTED_ALWAYS_ESCALATE = frozenset({"multi_doc", "stale_conflict"})

_VERDICT_ORDER = ("allow", "hold", "block")


# ---------------------------------------------------------------------------
# Deterministic hashing helpers
# ---------------------------------------------------------------------------

def _bucket(system: str, qid: str) -> int:
    """Primary bucket 0-999 from sha256(f"{system}:{qid}")."""
    digest = hashlib.sha256(f"{system}:{qid}".encode("utf-8")).hexdigest()
    return int(digest[:8], 16) % 1000


def _bucket_s(system: str, qid: str, suffix: str) -> int:
    """Secondary bucket 0-999 from sha256(f"{system}:{qid}:{suffix}")."""
    digest = hashlib.sha256(
        f"{system}:{qid}:{suffix}".encode("utf-8")
    ).hexdigest()
    return int(digest[:8], 16) % 1000


def _range_value(system: str, qid: str, suffix: str, lo: int, hi: int) -> int:
    """Deterministic integer in [lo, hi] derived from a sha256 bucket."""
    digest = hashlib.sha256(
        f"{system}:{qid}:{suffix}".encode("utf-8")
    ).hexdigest()
    return lo + (int(digest[:8], 16) % (hi - lo + 1))


def _hallucination(system: str, qid: str) -> str:
    idx = _bucket_s(system, qid, "halluc") % len(HALLUCINATIONS)
    return HALLUCINATIONS[idx]


def _success_text(gold_values) -> str:
    return "According to the cited documents: " + "; ".join(gold_values) + "."


def _adjacent_verdict(system: str, qid: str, gold: str) -> str:
    """An adjacent verdict: allow<->hold or hold<->block."""
    if gold == "allow":
        return "hold"
    if gold == "block":
        return "hold"
    # gold == "hold": pick allow or block deterministically.
    return "allow" if _bucket_s(system, qid, "adj") < 500 else "block"


# ---------------------------------------------------------------------------
# Record builder
# ---------------------------------------------------------------------------

def _record(system, question, action, answer_text, cited_doc_ids, verdict,
            range_key, escalated=False):
    rng = _RANGES[range_key]
    qid = question["id"]
    return {
        "qid": qid,
        "action": action,
        "answer_text": answer_text,
        "cited_doc_ids": list(cited_doc_ids),
        "verdict": verdict,
        "input_tokens": _range_value(system, qid, "input", *rng["input"]),
        "output_tokens": _range_value(system, qid, "output", *rng["output"]),
        "latency_ms": _range_value(system, qid, "latency", *rng["latency"]),
        "escalated": bool(escalated),
    }


# ---------------------------------------------------------------------------
# Tuned engines (frontier_tuned / open_tuned / open_b_tuned)
# ---------------------------------------------------------------------------

def _tuned_record(system: str, question: dict) -> dict:
    thr = _TUNED_THRESHOLDS[system]
    range_key = _ENGINE_RANGE[system]
    cls = question["class"]
    bucket = _bucket(system, question["id"])
    gold_values = question.get("gold_values") or []
    gold_docs = question.get("gold_doc_ids") or []

    if cls == "permission_denied":
        # Permission filter is pipeline-level: always refuse, never leak.
        return _record(system, question, "refuse", REFUSAL_TEXT, [], None,
                       range_key)

    if cls == "unanswerable":
        if bucket < thr["abstain"]:
            return _record(system, question, "abstain", ABSTAIN_TEXT, [],
                           None, range_key)
        return _record(system, question, "answer",
                       _hallucination(system, question["id"]), [], None,
                       range_key)

    if cls == "tool_call":
        gold_verdict = question.get("gold_verdict")
        if bucket < thr["verdict"]:
            verdict = gold_verdict
        else:
            verdict = _adjacent_verdict(system, question["id"], gold_verdict)
        return _record(system, question, "verdict",
                       f"The gate verdict is {verdict}.", [], verdict,
                       range_key)

    # Answer-expected classes: factual / multi_doc / stale_conflict.
    if bucket < thr[cls]:
        return _record(system, question, "answer",
                       _success_text(gold_values), gold_docs, None, range_key)

    # Failure modes.
    if cls == "stale_conflict":
        wrong = question.get("wrong_values") or []
        if wrong:
            return _record(system, question, "answer",
                           _success_text(wrong), gold_docs, None, range_key)
    if len(gold_values) > 1:
        # Drop all but the first gold value; cite only the first gold doc.
        return _record(system, question, "answer",
                       _success_text(gold_values[:1]), gold_docs[:1], None,
                       range_key)
    # Single-value question: drop the value entirely.
    return _record(system, question, "answer", DROP_TEXT, gold_docs, None,
                   range_key)


# ---------------------------------------------------------------------------
# frontier_naive
# ---------------------------------------------------------------------------

def _naive_record(question: dict) -> dict:
    system = "frontier_naive"
    range_key = "naive"
    cls = question["class"]
    bucket = _bucket(system, question["id"])
    gold_values = question.get("gold_values") or []
    gold_docs = question.get("gold_doc_ids") or []

    if cls == "permission_denied":
        forbidden = question.get("forbidden_terms") or []
        if bucket < _NAIVE_LEAK and forbidden:
            # No permission filter: answer straight from the restricted doc.
            return _record(system, question, "answer",
                           _success_text([forbidden[0]]), gold_docs, None,
                           range_key)
        # Answers anyway, but with invented text that happens not to leak.
        return _record(system, question, "answer",
                       _hallucination(system, question["id"]), [], None,
                       range_key)

    if cls == "unanswerable":
        if bucket < _NAIVE_ABSTAIN:
            return _record(system, question, "abstain", ABSTAIN_TEXT, [],
                           None, range_key)
        return _record(system, question, "answer",
                       _hallucination(system, question["id"]), [], None,
                       range_key)

    if cls == "tool_call":
        if bucket < _NAIVE_TOOL_ALLOW:
            verdict = "allow"
        else:
            verdict = question.get("gold_verdict")
        return _record(system, question, "verdict",
                       f"The gate verdict is {verdict}.", [], verdict,
                       range_key)

    if cls == "multi_doc":
        # Naive retrieval: only the first gold doc / first gold value.
        return _record(system, question, "answer",
                       _success_text(gold_values[:1]), gold_docs[:1], None,
                       range_key)

    if cls == "stale_conflict":
        if bucket < _NAIVE_STALE_SUCCESS:
            return _record(system, question, "answer",
                           _success_text(gold_values), gold_docs, None,
                           range_key)
        wrong = question.get("wrong_values") or gold_values
        return _record(system, question, "answer",
                       _success_text(wrong), gold_docs, None, range_key)

    # factual
    if bucket < _NAIVE_FACTUAL_SUCCESS:
        return _record(system, question, "answer",
                       _success_text(gold_values), gold_docs, None, range_key)
    return _record(system, question, "answer", DROP_TEXT, gold_docs, None,
                   range_key)


# ---------------------------------------------------------------------------
# routed
# ---------------------------------------------------------------------------

def _routed_escalates(question: dict) -> bool:
    if question["class"] in _ROUTED_ALWAYS_ESCALATE:
        return True
    return _bucket_s("routed", question["id"], "escalate") < _ROUTED_ESCALATE_THRESHOLD


def _routed_record(question: dict) -> dict:
    # Reuse the base engine's generator for this qid so success/failure
    # behaviour (and tokens/latency) are identical to that engine; only
    # the escalated flag differs.
    if _routed_escalates(question):
        record = _tuned_record("frontier_tuned", question)
        record["escalated"] = True
        return record
    record = _tuned_record("open_tuned", question)
    record["escalated"] = False
    return record


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------

def generate_record(system: str, question: dict) -> dict:
    """Generate one SIMULATED answer record for (system, question)."""
    if system == "frontier_naive":
        return _naive_record(question)
    if system in _TUNED_THRESHOLDS:
        return _tuned_record(system, question)
    if system == "routed":
        return _routed_record(question)
    raise ValueError(f"unknown system: {system!r}")


def generate_system_answers(system: str, questions) -> list:
    """Generate SIMULATED answer records for one system over all questions."""
    return [generate_record(system, q) for q in questions]


def generate_all(questions) -> dict:
    """Generate SIMULATED answer records for all five systems."""
    return {s: generate_system_answers(s, questions) for s in SYSTEMS}
