from benchmark.evaluator import evaluate_answer

def test_evaluate_answer_correct():
    expected = {"documents": 6}
    actual = {"documents": 6}
    result = evaluate_answer(actual, expected)
    assert result["score"] == 1

def test_evaluate_answer_incorrect():
    expected = {"documents": 6}
    actual = {"documents": 5}
    result = evaluate_answer(actual, expected)
    assert result["score"] == 0

def test_missing_field():
    expected = {"documents": 6}
    actual = {}
    result = evaluate_answer(actual, expected)
    assert result["score"] == 0.0