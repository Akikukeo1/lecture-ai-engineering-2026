import pytest

from app.gate import check_answer


@pytest.mark.parametrize(
    "answer,retrieved,expected",
    [
        ("（第2回・PDF p.52）", {(2, 52)}, True),
        ("（第2回・PDF p.99）", {(2, 52)}, False),
        ("第2回・PDF p.51, p.52", {(2, 51), (2, 52)}, True),
        ("第2回・PDF p.51, p.52", {(2, 51)}, False),
        ("第2回・PDF p.51、p.52", {(2, 51), (2, 52)}, True),
        ("第2回・PDF p.52", {(3, 52)}, False),
        ("第2回・PDF p.52、第3回・PDF p.10", {(2, 52), (3, 10)}, True),
        ("第2回・PDF p.52、第3回・PDF p.10", {(2, 52)}, False),
        ("第 2 回・PDF p. 52", {(2, 52)}, True),
        ("出典なし", {(2, 52)}, False),
        ("第2回・PDF p.52", set(), False),
    ],
)
def test_cited_pages_retrieved(answer, retrieved, expected):
    checks = check_answer(answer, ["search_materials"], [], 2, retrieved)
    assert checks["cited_pages_retrieved"] is expected
