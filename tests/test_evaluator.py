import pytest
from benchmark.evaluator import evaluate_answer

def test_evaluate_answer_correct():
    expected = {"documents": 6}
    actual = {"documents": 6}
    result = evaluate_answer(actual, expected)

    assert result["score"] == 1.0
    assert result["passed"] is True
    assert result["failed_fields"] == []

def test_evaluate_answer_incorrect():
    expected = {"documents": 6}
    actual = {"documents": 5}
    result = evaluate_answer(actual, expected)
    assert result["score"] == 0.0
    assert result["passed"] is False
    assert result["failed_fields"] == ["documents"]

def test_missing_field():
    expected = {"documents": 6}
    actual = {}
    result = evaluate_answer(actual, expected)
    assert result["score"] == 0.0
    assert result["passed"] is False
    assert result["failed_fields"] == ["documents"]

def test_partial_match():
    expected = {
        "catalogs": 20,
        "documents": 6,
        "accumulation_registers": 3
    }
    actual = {
        "catalogs": 20,
        "documents": 5,
        "accumulation_registers": 3
    }
    result = evaluate_answer(actual, expected)
    assert result["score"] == pytest.approx(2/3)
    assert result["passed"] is False
    assert result["failed_fields"] == ["documents"]

def test_empty_expected():
    expected = {}
    actual = {"documents": 6}
    result = evaluate_answer(actual, expected)

    assert result["score"] == 0.0
    assert result["passed"] is False
    assert result["failed_fields"] == []

def test_invalid_answer():
    expected = {
        "catalogs": 20,
        "documents": 5,
        "accumulation_registers": 3
    }
    actual = None
    result = evaluate_answer(actual, expected)

    assert result["score"] == 0.0
    assert result["passed"] is False
    assert result["total"] == 3
    assert result["correct"] == 0
    assert result["failed_fields"] == ["catalogs", "documents", "accumulation_registers"]