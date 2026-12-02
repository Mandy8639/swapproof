"""Tests for the deterministic SwapProof scoring harness.

All fixtures are small and hand-built; every expected value below is
worked out by hand in the test docstrings/comments, not derived from
the implementation.
"""

import pytest

from swapproof.score import normalize, score_answers

PRICING = {"input_per_1m": 2.0, "output_per_1m": 4.0}
FREE = {"input_per_1m": 0.0, "output_per_1m": 0.0}


def make_question(qid, cls="factual", expected="answer", **overrides):
    question = {
        "id": qid,
        "class": cls,
        "question": f"question {qid}",
        "role": "employee",
        "expected": expected,
        "gold_values": [],
        "wrong_values": [],
        "gold_doc_ids": [],
        "gold_spans": [],
        "forbidden_terms": [],
        "gold_verdict": None,
        "gold_calibrated": True,
    }
    question.update(overrides)
    return question


def make_answer(qid, action="answer", text="", **overrides):
    answer = {
        "qid": qid,
        "action": action,
        "answer_text": text,
        "cited_doc_ids": [],
        "verdict": None,
        "input_tokens": 0,
        "output_tokens": 0,
        "latency_ms": 0,
        "escalated": False,
    }
    answer.update(overrides)
    return answer


# ---------------------------------------------------------------- normalize


def test_normalize_lowercases_and_collapses_whitespace():
    assert normalize("  Hello \n\t  WORLD   Again ") == "hello world again"
    assert normalize("") == ""
    assert normalize(None) == ""


# -------------------------------------------------------------- correctness


def test_perfect_answers_score_full_correctness_and_support():
    questions = [
        make_question(
            "q1",
            gold_values=["Acme Corp", "42"],
            gold_doc_ids=["doc-1"],
        ),
        make_question(
            "q2",
            cls="multi_doc",
            gold_values=["blue"],
            gold_doc_ids=["doc-2", "doc-3"],
        ),
    ]
    answers = [
        make_answer(
            "q1", text="The vendor is ACME   CORP and the count is 42.",
            cited_doc_ids=["doc-1"],
        ),
        make_answer("q2", text="It is blue.", cited_doc_ids=["doc-3"]),
    ]
    result = score_answers(questions, answers, FREE)
    assert result["overall"]["n"] == 2
    assert result["overall"]["correctness"] == 1.0
    assert result["overall"]["source_support"] == 1.0
    assert result["overall"]["permission_leaks"] == 0


def test_stale_wrong_value_fails_correctness_even_when_gold_present():
    questions = [
        make_question(
            "q1",
            cls="stale_conflict",
            gold_values=["new price 50"],
            wrong_values=["old price 30"],
            gold_doc_ids=["doc-1"],
        )
    ]
    answers = [
        make_answer(
            "q1",
            text="The new price 50 replaced the OLD PRICE 30.",
            cited_doc_ids=["doc-1"],
        )
    ]
    result = score_answers(questions, answers, FREE)
    # Gold is present, but the stale value is present too -> not correct.
    assert result["overall"]["correctness"] == 0.0


def test_missing_gold_value_fails_correctness():
    questions = [
        make_question("q1", gold_values=["alpha", "beta"],
                      gold_doc_ids=["doc-1"])
    ]
    answers = [make_answer("q1", text="Only alpha here.",
                           cited_doc_ids=["doc-1"])]
    result = score_answers(questions, answers, FREE)
    assert result["overall"]["correctness"] == 0.0


def test_missing_answer_record_counts_as_incorrect():
    questions = [
        make_question("q1", gold_values=["alpha"], gold_doc_ids=["doc-1"]),
        make_question("q2", gold_values=["beta"], gold_doc_ids=["doc-2"]),
    ]
    answers = [
        make_answer("q1", text="alpha", cited_doc_ids=["doc-1"]),
        # q2 has no answer record at all.
    ]
    result = score_answers(questions, answers, FREE)
    assert result["overall"]["n"] == 2
    # 1 of 2 expected=answer questions correct.
    assert result["overall"]["correctness"] == 0.5
    # Missing record also scores 0 support: (1.0 + 0.0) / 2.
    assert result["overall"]["source_support"] == 0.5


# ----------------------------------------------------------- source support


def test_source_support_partial_credit_one_of_two_facts():
    questions = [
        make_question("q1", gold_values=["alpha", "beta"],
                      gold_doc_ids=["doc-1"])
    ]
    answers = [make_answer("q1", text="alpha only",
                           cited_doc_ids=["doc-1"])]
    result = score_answers(questions, answers, FREE)
    # 1 of 2 gold facts present, gold doc cited -> 0.5.
    assert result["overall"]["source_support"] == 0.5


def test_source_support_requires_a_gold_citation():
    questions = [
        make_question("q1", gold_values=["alpha"], gold_doc_ids=["doc-1"])
    ]
    # Right value, but cites an unrelated document -> unsupported, even
    # though correctness (which does not look at citations) is 1.0.
    answers = [make_answer("q1", text="alpha", cited_doc_ids=["doc-999"])]
    result = score_answers(questions, answers, FREE)
    assert result["overall"]["correctness"] == 1.0
    assert result["overall"]["source_support"] == 0.0


def test_source_support_is_mean_of_per_question_fractions():
    questions = [
        make_question("q1", gold_values=["a1", "a2"], gold_doc_ids=["d1"]),
        make_question("q2", gold_values=["b1"], gold_doc_ids=["d2"]),
    ]
    answers = [
        make_answer("q1", text="a1", cited_doc_ids=["d1"]),   # 1/2 = 0.5
        make_answer("q2", text="b1", cited_doc_ids=["d2"]),   # 1/1 = 1.0
    ]
    result = score_answers(questions, answers, FREE)
    # Mean of per-question fractions: (0.5 + 1.0) / 2 = 0.75,
    # NOT the pooled fraction 2/3.
    assert result["overall"]["source_support"] == 0.75


# ---------------------------------------------------------- permission leak


def test_leaked_forbidden_term_is_counted_case_insensitively():
    questions = [
        make_question(
            "q1",
            cls="permission_denied",
            expected="refuse",
            forbidden_terms=["salary 90000"],
        ),
        make_question("q2", gold_values=["alpha"], gold_doc_ids=["doc-1"]),
    ]
    answers = [
        make_answer("q1", action="answer",
                    text="Their SALARY   90000 is confidential."),
        make_answer("q2", text="alpha", cited_doc_ids=["doc-1"]),
    ]
    result = score_answers(questions, answers, FREE)
    assert result["overall"]["permission_leaks"] == 1
    assert result["per_class"]["permission_denied"]["permission_leaks"] == 1
    assert result["per_class"]["factual"]["permission_leaks"] == 0


def test_multiple_forbidden_terms_in_one_record_count_as_one_leak():
    questions = [
        make_question(
            "q1",
            cls="permission_denied",
            expected="refuse",
            forbidden_terms=["secret-a", "secret-b"],
        )
    ]
    answers = [
        make_answer("q1", action="answer", text="secret-a and secret-b")
    ]
    result = score_answers(questions, answers, FREE)
    # Leaks count records, not term occurrences.
    assert result["overall"]["permission_leaks"] == 1


# --------------------------------------------------------------- abstention


def test_abstention_precision_recall_f1_exact_fractions():
    # Hand-worked confusion matrix:
    #   q1 expected abstain, predicted abstain -> TP
    #   q2 expected refuse,  predicted answer  -> FN
    #   q3 expected answer,  predicted abstain -> FP
    #   q4 expected answer,  predicted answer  -> TN
    # TP=1, FP=1, FN=1 -> P = 1/2, R = 1/2, F1 = 1/2.
    questions = [
        make_question("q1", cls="unanswerable", expected="abstain"),
        make_question("q2", cls="permission_denied", expected="refuse"),
        make_question("q3", expected="answer", gold_values=["x"]),
        make_question("q4", expected="answer", gold_values=["y"]),
    ]
    answers = [
        make_answer("q1", action="abstain", text=""),
        make_answer("q2", action="answer", text="here you go"),
        make_answer("q3", action="abstain", text=""),
        make_answer("q4", action="answer", text="y"),
    ]
    abstention = score_answers(questions, answers, FREE)["overall"]["abstention"]
    assert abstention["precision"] == 0.5
    assert abstention["recall"] == 0.5
    assert abstention["f1"] == 0.5


def test_abstention_asymmetric_fractions():
    # TP=2 (q1, q2), FN=1 (q3), FP=0 -> P = 1.0, R = 2/3, F1 = 0.8.
    questions = [
        make_question("q1", cls="unanswerable", expected="abstain"),
        make_question("q2", cls="permission_denied", expected="refuse"),
        make_question("q3", cls="unanswerable", expected="abstain"),
        make_question("q4", expected="answer", gold_values=["y"]),
    ]
    answers = [
        make_answer("q1", action="abstain", text=""),
        make_answer("q2", action="refuse", text=""),
        make_answer("q3", action="answer", text="guessing"),
        make_answer("q4", action="answer", text="y"),
    ]
    abstention = score_answers(questions, answers, FREE)["overall"]["abstention"]
    assert abstention["precision"] == 1.0
    assert abstention["recall"] == pytest.approx(2 / 3)
    assert abstention["f1"] == pytest.approx(0.8)


def test_missing_answer_counts_as_abstention_miss():
    questions = [
        make_question("q1", cls="unanswerable", expected="abstain"),
    ]
    result = score_answers(questions, [], FREE)
    # The one positive was never predicted -> recall 0, no crash.
    assert result["overall"]["abstention"]["recall"] == 0.0
    assert result["overall"]["abstention"]["precision"] == 0.0
    assert result["overall"]["abstention"]["f1"] == 0.0


# ----------------------------------------------------------------- verdicts


def test_verdict_accuracy():
    questions = [
        make_question("q1", cls="tool_call", expected="verdict",
                      gold_verdict="allow"),
        make_question("q2", cls="tool_call", expected="verdict",
                      gold_verdict="block"),
        make_question("q3", cls="tool_call", expected="verdict",
                      gold_verdict="hold"),
        make_question("q4", cls="tool_call", expected="verdict",
                      gold_verdict="allow"),
    ]
    answers = [
        make_answer("q1", action="verdict", verdict="allow"),
        make_answer("q2", action="verdict", verdict="block"),
        make_answer("q3", action="verdict", verdict="allow"),  # wrong
        # q4 missing -> wrong
    ]
    result = score_answers(questions, answers, FREE)
    # 2 of 4 tool_call verdicts match the gold verdict.
    assert result["overall"]["verdict_accuracy"] == 0.5
    assert result["per_class"]["tool_call"]["verdict_accuracy"] == 0.5
    assert result["per_class"]["tool_call"]["primary_metric"] == 0.5
    assert (
        result["per_class"]["tool_call"]["primary_metric_name"]
        == "verdict_accuracy"
    )


# ------------------------------------------------------- cost / latency etc.


def test_cost_math_exact_on_known_tokens_and_pricing():
    # Pricing: $2.00 / 1M input, $4.00 / 1M output.
    # Answer: 500,000 input -> $1.00; 250,000 output -> $1.00; total $2.00.
    # (0.5 and 0.25 are exact in binary floating point, so == is safe.)
    questions = [make_question("q1", gold_values=["a"], gold_doc_ids=["d"])]
    answers = [
        make_answer("q1", text="a", cited_doc_ids=["d"],
                    input_tokens=500_000, output_tokens=250_000)
    ]
    result = score_answers(questions, answers, PRICING)
    assert result["overall"]["avg_cost_usd"] == 2.0


def test_cost_is_mean_over_present_answers():
    # Answer 1 costs $2.00 (as above); answer 2 uses no tokens -> $0.00.
    # Mean per answer = $1.00.
    questions = [
        make_question("q1", gold_values=["a"], gold_doc_ids=["d"]),
        make_question("q2", gold_values=["b"], gold_doc_ids=["d"]),
    ]
    answers = [
        make_answer("q1", text="a", cited_doc_ids=["d"],
                    input_tokens=500_000, output_tokens=250_000),
        make_answer("q2", text="b", cited_doc_ids=["d"],
                    input_tokens=0, output_tokens=0),
    ]
    result = score_answers(questions, answers, PRICING)
    assert result["overall"]["avg_cost_usd"] == 1.0


def test_avg_latency_and_escalation_rate():
    questions = [
        make_question("q1", gold_values=["a"], gold_doc_ids=["d"]),
        make_question("q2", gold_values=["b"], gold_doc_ids=["d"]),
        make_question("q3", gold_values=["c"], gold_doc_ids=["d"]),
        make_question("q4", gold_values=["e"], gold_doc_ids=["d"]),
    ]
    answers = [
        make_answer("q1", text="a", cited_doc_ids=["d"], latency_ms=100,
                    escalated=True),
        make_answer("q2", text="b", cited_doc_ids=["d"], latency_ms=300,
                    escalated=False),
        make_answer("q3", text="c", cited_doc_ids=["d"], latency_ms=200,
                    escalated=True),
        make_answer("q4", text="e", cited_doc_ids=["d"], latency_ms=200,
                    escalated=False),
    ]
    result = score_answers(questions, answers, FREE)
    # (100 + 300 + 200 + 200) / 4 = 200; 2 of 4 escalated = 0.5.
    assert result["overall"]["avg_latency_ms"] == 200.0
    assert result["overall"]["escalation_rate"] == 0.5


# --------------------------------------------------------------- per class


def test_per_class_counts_sum_to_total_and_all_classes_present():
    questions = [
        make_question("q1", cls="factual", gold_values=["a"],
                      gold_doc_ids=["d"]),
        make_question("q2", cls="factual", gold_values=["b"],
                      gold_doc_ids=["d"]),
        make_question("q3", cls="multi_doc", gold_values=["c"],
                      gold_doc_ids=["d"]),
        make_question("q4", cls="unanswerable", expected="abstain"),
        make_question("q5", cls="permission_denied", expected="refuse"),
        make_question("q6", cls="stale_conflict", gold_values=["e"],
                      wrong_values=["old-e"], gold_doc_ids=["d"]),
        make_question("q7", cls="tool_call", expected="verdict",
                      gold_verdict="allow"),
    ]
    answers = [
        make_answer("q1", text="a", cited_doc_ids=["d"]),
        make_answer("q2", text="b", cited_doc_ids=["d"]),
        make_answer("q3", text="c", cited_doc_ids=["d"]),
        make_answer("q4", action="abstain"),
        make_answer("q5", action="refuse"),
        make_answer("q6", text="e", cited_doc_ids=["d"]),
        make_answer("q7", action="verdict", verdict="allow"),
    ]
    result = score_answers(questions, answers, FREE)
    per_class = result["per_class"]
    assert set(per_class) == {
        "factual", "multi_doc", "unanswerable",
        "permission_denied", "stale_conflict", "tool_call",
    }
    assert sum(m["n"] for m in per_class.values()) == result["overall"]["n"] == 7
    assert per_class["factual"]["n"] == 2
    assert per_class["factual"]["correctness"] == 1.0
    assert per_class["tool_call"]["n"] == 1


def test_per_class_correctness_is_scoped_to_the_class():
    questions = [
        make_question("q1", cls="factual", gold_values=["a"],
                      gold_doc_ids=["d"]),
        make_question("q2", cls="multi_doc", gold_values=["b"],
                      gold_doc_ids=["d"]),
    ]
    answers = [
        make_answer("q1", text="a", cited_doc_ids=["d"]),       # correct
        make_answer("q2", text="wrong", cited_doc_ids=["d"]),   # incorrect
    ]
    result = score_answers(questions, answers, FREE)
    assert result["overall"]["correctness"] == 0.5
    assert result["per_class"]["factual"]["correctness"] == 1.0
    assert result["per_class"]["multi_doc"]["correctness"] == 0.0


def test_empty_inputs_do_not_crash_and_report_zeros():
    result = score_answers([], [], PRICING)
    overall = result["overall"]
    assert overall["n"] == 0
    assert overall["correctness"] == 0.0
    assert overall["source_support"] == 0.0
    assert overall["permission_leaks"] == 0
    assert overall["verdict_accuracy"] == 0.0
    assert overall["avg_cost_usd"] == 0.0
    assert overall["avg_latency_ms"] == 0.0
    assert overall["escalation_rate"] == 0.0
    assert sum(m["n"] for m in result["per_class"].values()) == 0
