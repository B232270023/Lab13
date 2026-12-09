import pytest

import calc


@pytest.mark.parametrize(
    ("score", "expected"),
    [
        (0, "F"),
        (59.99, "F"),
        (60, "D"),
        (69.99, "D"),
        (70, "C"),
        (79.99, "C"),
        (80, "B"),
        (89.99, "B"),
        (90, "A"),
        (100, "A"),
    ],
)
def test_letter_grade_thresholds(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, 100.01])
def test_letter_grade_rejects_invalid_score(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


@pytest.mark.parametrize(
    ("scores", "expected"),
    [([90], 4), ([90, 80, 70, 60, 59], 2), ([100, 90, 0], 8 / 3)],
)
def test_gpa_uses_grade_points(scores, expected):
    assert calc.gpa(scores) == pytest.approx(expected)


def test_empty_gpa_raises():
    with pytest.raises(ValueError):
        calc.gpa([])


@pytest.mark.parametrize(
    ("gpa", "credits", "violation", "expected"),
    [
        (3.8, 15, False, 100),
        (3.8, 14, False, 70),
        (3.79, 15, False, 70),
        (3.4, 12, False, 70),
        (3.4, 11, False, 50),
        (3.39, 12, False, 50),
        (3.0, 0, False, 50),
        (2.99, 30, False, 0),
        (4.0, 30, True, 0),
    ],
)
def test_scholarship_thresholds(gpa, credits, violation, expected):
    assert calc.scholarship(gpa, credits, violation) == expected


@pytest.mark.parametrize("gpa", [-0.01, 4.01])
def test_scholarship_rejects_invalid_gpa(gpa):
    with pytest.raises(ValueError):
        calc.scholarship(gpa, 15, False)


@pytest.mark.parametrize(
    ("components", "expected"),
    [
        ((0, 0, 0, 0, 0), 0),
        ((10, 40, 10, 10, 30), 100),
        ((6, 25, 4, 8, 17), 60),
    ],
)
def test_total_score_sums_the_components(components, expected):
    assert calc.total_score(*components) == expected


@pytest.mark.parametrize(
    "components",
    [
        (11, 0, 0, 0, 0),
        pytest.param(
            (0, 41, 0, 0, 0),
            marks=pytest.mark.xfail(
                strict=True,
                raises=pytest.fail.Exception,
                reason="Starter accepts lab=41 although the specification caps it at 40",
            ),
            id="lab-above-40",
        ),
        (0, 0, 11, 0, 0),
        (0, 0, 0, 0, 31),
    ],
)
def test_total_score_rejects_scores_above_component_limits(components):
    with pytest.raises(ValueError):
        calc.total_score(*components)
