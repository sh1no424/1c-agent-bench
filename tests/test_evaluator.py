import pytest
from benchmark.evaluator import evaluate_answer, parse_answer
@pytest.mark.parametrize(
    "actual, expected, expected_score, expected_passed, expected_failed_fields, expected_status",
    [
        (
            {"catalogs": 20, "documents": 6, "accumulation_registers": 3}, 
            {"catalogs": 20, "documents": 6, "accumulation_registers": 3},
            1.0,
            True,
            [],
            "passed"
        ),
        (
            {"catalogs": 20, "documents": 6, "accumulation_registers": 3}, 
            {"catalogs": 19, "documents": 5, "accumulation_registers": 2},
            0.0,
            False,
            ["catalogs", "documents", "accumulation_registers"],
            "incorrect_answer"
        ),
                
        (
            None, 
            {"catalogs": 20, "documents": 6, "accumulation_registers": 3},
            0.0,
            False,
            ["catalogs", "documents", "accumulation_registers"],
            "invalid_format"
        ),
        (
            {"catalogs": 20, "documents": 6, "accumulation_registers": 3}, 
            {"catalogs": 20, "documents": 5, "accumulation_registers": 3},
            2/3,
            False,
            ["documents"],
            "incorrect_answer"
        ),
        (
            {}, 
            {"catalogs": 20, "documents": 5, "accumulation_registers": 3},
            0.0,
            False,
            ["catalogs", "documents", "accumulation_registers"],
            "incorrect_answer"
        ),
        (
            {"catalogs": 20, "documents": 6, "accumulation_registers": 3}, 
            {},
            0.0,
            False,
            [],
            "not_evaluated"
        ),
    ]
)
def test_evaluator_answer(actual, expected, expected_score, expected_passed, expected_failed_fields, expected_status):
    result = evaluate_answer(actual, expected, "json" )

    assert result["score"] == pytest.approx(expected_score)
    assert result["passed"] == expected_passed
    assert result["failed_fields"] == expected_failed_fields
    assert result["status"] == expected_status


@pytest.mark.parametrize(
        "text, expected",
        [
            ('{"documents": 6}', {"documents": 6}),
            ("Найдено 6 документов", None),
            ("[1,2,3]", None),
            ("", None),
            ('{"documents": ', None),
            ('```json {"documents": 6}```', {"documents": 6})

        ]
)
def test_parse_answer(text, expected):
    events = [
        {
            "type": "text",
            "part": {
                "text": text
            }
        }
    ]
    result = parse_answer(events)
    assert result == expected