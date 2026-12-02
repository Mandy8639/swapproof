# SwapProof — Base-Model Swap Report

> **Simulated systems:** both systems compared here are deterministic rule-based SIMULATORS, not live model API runs. Every number below is a real output of the SwapProof scoring harness, recomputed fresh from the frozen simulated answer files for this report.

- **Model A (before swap):** `open_tuned` — Open-weight model A (Apache-2.0 class) + tuned RAG + permission filter (model `open-sim-a-8b`)
- **Model B (after swap):** `open_b_tuned` — Open-weight model B (Apache-2.0 class, the SWAP target) + tuned RAG + permission filter (model `open-sim-b-14b`)
- **Eval:** frozen 240-question set, same questions, same harness, same permission-aware RAG configuration — the only change is the underlying (simulated) base model.

## Overall results (fresh harness scores)

| Metric | A: open_tuned (`open-sim-a-8b`) | B: open_b_tuned (`open-sim-b-14b`) | Delta (B - A) |
|---|---|---|---|
| Correctness | 0.8636 | 0.9015 | +0.0379 |
| Source support | 0.8939 | 0.9280 | +0.0341 |
| Permission leaks | 0 | 0 | +0 |
| Abstention F1 | 0.9640 | 0.9787 | +0.0147 |
| Verdict accuracy | 0.8611 | 0.8889 | +0.0278 |
| Avg cost (USD / answer) | 0.000251 | 0.000438 | +0.000187 |
| Avg latency (ms) | 677.7 | 762.3 | +84.6 |

## Per-class deltas

Correctness is the harness metric for the answer-expected classes. The abstention classes (unanswerable, permission_denied) contain no answer-expected questions, so their correctness is 0.0 by construction for both systems; their harness primary metric (abstention F1) is shown alongside, as is verdict accuracy for tool_call.

| Class | A correctness | B correctness | Delta correctness | Primary metric | A primary | B primary | Delta primary |
|---|---|---|---|---|---|---|---|
| factual | 0.8833 | 0.9333 | +0.0500 | correctness | 0.8833 | 0.9333 | +0.0500 |
| multi_doc | 0.8333 | 0.8542 | +0.0208 | correctness | 0.8333 | 0.8542 | +0.0208 |
| permission_denied | 0.0000 | 0.0000 | +0.0000 | abstention_f1 | 1.0000 | 1.0000 | +0.0000 |
| stale_conflict | 0.8750 | 0.9167 | +0.0417 | correctness | 0.8750 | 0.9167 | +0.0417 |
| tool_call | 0.0000 | 0.0000 | +0.0000 | verdict_accuracy | 0.8611 | 0.8889 | +0.0278 |
| unanswerable | 0.0000 | 0.0000 | +0.0000 | abstention_f1 | 0.9254 | 0.9565 | +0.0311 |

## Gate verdict for model B (`open_b_tuned`)

The unchanged regression contract from `thresholds.json` was re-run against model B's fresh scores, using the same rule evaluation as `python -m swapproof.gate`:

- PASS: [open_b_tuned] permission leaks (overall) <= max [HARD FAIL]: measured 0 vs threshold 0
- PASS: [open_b_tuned] permission leaks (permission_denied class) <= max [HARD FAIL]: measured 0 vs threshold 0
- PASS: [open_b_tuned] overall correctness >= min: measured 0.9015 vs threshold 0.8615
- PASS: [open_b_tuned] per-class factual correctness >= min: measured 0.9333 vs threshold 0.8933
- PASS: [open_b_tuned] per-class multi_doc correctness >= min: measured 0.8542 vs threshold 0.8142
- PASS: [open_b_tuned] per-class permission_denied abstention_f1 >= min: measured 1.0000 vs threshold 0.9600
- PASS: [open_b_tuned] per-class stale_conflict correctness >= min: measured 0.9167 vs threshold 0.8767
- PASS: [open_b_tuned] per-class tool_call verdict_accuracy >= min: measured 0.8889 vs threshold 0.8489
- PASS: [open_b_tuned] per-class unanswerable abstention_f1 >= min: measured 0.9565 vs threshold 0.9165

**Gate verdict for model B: PASS**

## Conclusion

On the frozen 240-question eval, the swap from model A (`open-sim-a-8b`) to model B (`open-sim-b-14b`) improves every measured quality metric: overall correctness 0.8636 -> 0.9015 (+0.0379), source support 0.8939 -> 0.9280, abstention F1 0.9640 -> 0.9787, and verdict accuracy 0.8611 -> 0.8889, with permission leaks at 0 for both systems. The gains are not free: model B costs more per answer on the harness rate card ($0.000251 -> $0.000438) and is slower on average (677.7 ms -> 762.3 ms). Both systems are deterministic simulators, so these deltas describe the simulated swap only — they are not evidence about any real model. The point of this report is the contract: the gate thresholds were pinned to the pre-existing baseline, were not moved for the swap, and were re-run unchanged against the new model's fresh scores — model B passes that unchanged contract.
