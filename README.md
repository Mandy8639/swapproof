# SwapProof

[![ci](https://github.com/Mandy8639/swapproof/actions/workflows/ci.yml/badge.svg)](https://github.com/Mandy8639/swapproof/actions/workflows/ci.yml)

**Live demo: [mandy8639.github.io/swapproof](https://mandy8639.github.io/swapproof/)**

A **base-model-swap regression harness for a permission-aware RAG assistant**.
Freeze one eval contract — correctness, source-support, permission safety,
abstention, and allow/hold/block tool-call gating — score several
model/retrieval configurations against it, gate CI on regressions, and then
**swap the base model with one config change and re-run the identical
contract** to prove the improvement carried forward.

Built for YC Winter 2027 RFS #11, *Own Your Intelligence* (Jon Xu): *"turn
workflows into evals, expertise into training data, production failures into
improvements, and carry all of it forward with each new base model."*

> **Honesty labels — read first.** The corpus and eval set are **synthetic**
> (fictional company "Meridian Lane Logistics"). The five systems under test
> are **deterministic, rule-based simulators**, not live frontier/open model
> API runs — nothing here claims otherwise. What *is* real: the scoring
> harness, the gate, and every number below, all computed by
> `src/swapproof/score.py` from the frozen answer files in `answers/`.
> `models.json` documents the live-mode path (real provider config) as an
> interface only. Prices in `models.json` are illustrative figures used to
> price the frozen token fields, not measured bills.

## Why this repo exists (Phase 0 sweep verdict)

Before building, all **67 repos** in this account were swept and the 8
closest READMEs read in full ([SWEEP.md](SWEEP.md)). Every ingredient
already existed somewhere — regression differing
([checkpoint-eval-agent](https://github.com/Mandy8639/checkpoint-eval-agent)),
allow/hold/block gating
([reliable-gate](https://github.com/Mandy8639/reliable-gate)),
frontier-vs-open comparison
([erp-finetune-agent](https://github.com/Mandy8639/erp-finetune-agent)), a
CI regression gate (text-to-sql-agent), permission-filtered retrieval
(internal-systems-agent) — but **none** combined them into one frozen
contract for one permission-aware RAG assistant with a counted
permission-leak metric and a config-driven base-model swap re-run.
SwapProof reuses those patterns and builds only that missing combination.
It is a *regression harness*, not a model-selection recommender. Full spec:
[SPEC.md](SPEC.md).

## The frozen contract

- **Corpus:** 36 synthetic documents (handbook / product / support /
  policy), each with an access tier (`public` / `internal` / `restricted`)
  and allowed roles (`customer`, `support_rep`, `employee`, `manager`,
  `admin`); 166 facts; 6 topics exist in superseded v1 + current v2
  editions. Frozen and hashed — SHA-256 in `data/corpus_hash.txt`.
- **Eval set:** **240 questions** in exactly 6 classes — factual (60),
  multi-doc synthesis (48), unanswerable → abstain (36), permission-denied
  → refuse without leaking (36), stale/conflicting-doc (24), tool-call →
  allow/hold/block (36, split 12/12/12). A **52-question gold subset** was
  hand-checked against the corpus, with gold answers and source spans —
  see [GOLD_REVIEW.md](GOLD_REVIEW.md).
- **Scoring:** deterministic, no LLM judge. Correctness = all gold values
  present and no stale/wrong value; source-support = gold facts backed by
  a cited document; permission leak = any restricted value in an answer;
  abstention precision/recall/F1; verdict accuracy; cost and latency from
  the frozen token/latency fields.

## Scorecard (real harness output, n = 240 per system)

| System | Correctness | Source support | Permission leaks | Abstention F1 | Verdict accuracy | Avg cost / answer | Avg latency |
|---|---|---|---|---|---|---|---|
| Frontier + tuned RAG | **96.2%** | **97.0%** | 0 | 0.986 | 91.7% | $0.0073 | 1,569 ms |
| Routed (open first, escalate 52.9%) | 92.4% | 93.2% | 0 | 0.964 | 83.3% | $0.0040 † | 1,142 ms |
| Open model B + tuned RAG | 90.2% | 92.8% | 0 | 0.979 | 88.9% | $0.0004 | 762 ms |
| Open model A + tuned RAG | 86.4% | 89.4% | 0 | 0.964 | 86.1% | $0.0003 | 678 ms |
| Frontier + naive RAG (no permission filter) | 43.9% | 62.1% | **31** | 0.130 | 44.4% | $0.0037 | 914 ms |

† Routed cost is computed per record (escalated records at frontier rates,
the rest at open rates; `cost_method` in `results/scorecard.json`).

Per-class correctness (factual / multi-doc / stale-conflict):
frontier+tuned 96.7% / 95.8% / 95.8% · routed 88.3% / 95.8% / 95.8% ·
open B 93.3% / 85.4% / 91.7% · open A 88.3% / 83.3% / 87.5% ·
naive 73.3% / **0.0%** / 58.3%. All tuned/routed systems refuse all 36
permission-denied questions (leaks 0, class F1 1.000); the naive system
leaks on 31 of 36. One honest blemish: routed verdict accuracy (83.3%)
sits *below* open A's (86.1%) — the escalated share of tool-call questions
drew the frontier simulator's failures. It is reported, not hidden.
Full per-class data: `results/scorecard.json` and the live demo.

## The swap finale

One config change in `models.json` — the tuned open-model system runs
`open-sim-a-8b` (A) vs `open-sim-b-14b` (B) — then the identical frozen
contract re-runs. Result ([SWAP_REPORT.md](SWAP_REPORT.md), generated from
fresh harness scores): correctness **+3.8 pts** (86.4% → 90.2%),
source support +3.4 pts, abstention F1 +1.5 pts, verdict accuracy
+2.8 pts, leaks 0 → 0 — at +$0.00019/answer and +85 ms latency. Model B
**passes the CI gate** under the unchanged contract.

## The CI gate

`thresholds.json` pins the contract for the two candidate systems
(`routed`, `open_b_tuned`): every threshold is the measured baseline
minus 0.04, recorded next to its measured value in the file.
**Permission leaks > 0 is a hard fail**, overall and in the
permission-denied class. `python -m swapproof.gate` recomputes all scores
fresh from the answer files (never trusting the scorecard) and exits
non-zero on any breach — currently **PASS, 18/18 rules**. The GitHub
Action additionally regenerates every artefact and fails on
`git diff` — committed numbers must be reproducible, byte for byte.

## Run it ($0, offline, no API keys)

```bash
PYTHONPATH=src python -m swapproof.build_data        # frozen corpus + eval set
PYTHONPATH=src python -m swapproof.generate_answers answers
PYTHONPATH=src python -m swapproof.report            # results/scorecard.json + docs/data.json
PYTHONPATH=src python -m swapproof.gate              # PASS/FAIL per rule
PYTHONPATH=src python -m swapproof.swap_report       # SWAP_REPORT.md
PYTHONPATH=src python -m pytest                      # 20 harness tests
```

## Not in v1

No fine-tuning platform or training UI; no gateway/router product; no
observability dashboard product; no multi-tenancy/auth; no second
vertical; no live API calls. See SPEC.md.

## Layout

`src/swapproof/` — `corpus_data.py` (Corpus Architect), `eval_gen.py`
(Eval Designer), `score.py` (Harness Engineer), `systems.py` (Systems
Modeler), `gate.py` / `swap_report.py` (Gatekeeper), `report.py` /
`build_data.py` / `generate_answers.py` (integration). `data/` frozen
corpus + eval, `answers/` frozen simulated outputs, `results/` scorecard,
`docs/` the static demo (Demo Builder), `tests/` harness tests.

*Built by a 9-role agent team (Team Lead + Scout, Corpus Architect, Eval
Designer, Harness Engineer, Systems Modeler, Gatekeeper, Demo Builder,
Independent Verifier) — each phase above is that role's delivered work,
integrated and re-verified by the Team Lead.*
