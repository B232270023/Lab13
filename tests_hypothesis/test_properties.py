import pytest
from hypothesis import given
from hypothesis import strategies as st

import calc


SCORES = st.integers(min_value=0, max_value=100)
GPA_VALUES = st.floats(min_value=0, max_value=4)
CREDIT_VALUES = st.integers(min_value=0, max_value=60)
SCORE_LIMITS = (10, 40, 10, 10, 30)
VALID_COMPONENTS = st.tuples(
    *(st.integers(min_value=0, max_value=limit) for limit in SCORE_LIMITS)
)
GRADE_POINTS = {"F": 0, "D": 1, "C": 2, "B": 3, "A": 4}


# Output set and monotonicity
@given(score=SCORES)
def test_letter_grade_in_valid_set(score):
    assert calc.letter_grade(score) in GRADE_POINTS


@given(first=SCORES, second=SCORES)
def test_letter_grade_points_do_not_decrease(first, second):
    lower, higher = sorted((first, second))
    assert GRADE_POINTS[calc.letter_grade(lower)] <= GRADE_POINTS[
        calc.letter_grade(higher)
    ]


# Error contract
@given(
    score=st.one_of(
        st.integers(min_value=-20, max_value=-1),
        st.integers(min_value=101, max_value=120),
    )
)
def test_letter_grade_rejects_scores_outside_range(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# Range invariant and metamorphic relation
@given(scores=st.lists(SCORES, min_size=1, max_size=20))
def test_gpa_is_bounded_and_order_independent(scores):
    result = calc.gpa(scores)
    assert 0 <= result <= 4
    assert result == calc.gpa(list(reversed(scores)))


@given(bad_score=st.integers(min_value=101, max_value=120))
def test_gpa_rejects_empty_lists_and_invalid_scores(bad_score):
    with pytest.raises(ValueError):
        calc.gpa([])
    with pytest.raises(ValueError):
        calc.gpa([95, bad_score])


@given(gpa=GPA_VALUES, credits=CREDIT_VALUES, violation=st.booleans())
def test_scholarship_has_allowed_output_and_honors_violation(gpa, credits, violation):
    result = calc.scholarship(gpa, credits, violation)
    assert result in {0, 50, 70, 100}
    if violation:
        assert result == 0


@given(gpa_a=GPA_VALUES, gpa_b=GPA_VALUES, credits=CREDIT_VALUES)
def test_scholarship_does_not_decrease_as_gpa_increases(gpa_a, gpa_b, credits):
    lower, higher = sorted((gpa_a, gpa_b))
    assert calc.scholarship(lower, credits, False) <= calc.scholarship(
        higher, credits, False
    )


@given(gpa=GPA_VALUES, credits=CREDIT_VALUES)
def test_scholarship_rejects_invalid_gpa_and_credits(gpa, credits):
    with pytest.raises(ValueError):
        calc.scholarship(-1, credits, False)
    with pytest.raises(ValueError):
        calc.scholarship(5, credits, False)
    with pytest.raises(ValueError):
        calc.scholarship(gpa, -1, False)


@given(components=VALID_COMPONENTS)
def test_valid_total_is_bounded_and_unchanged_by_swapping_quizzes(components):
    attendance, lab, quiz1, quiz2, exam = components
    total = calc.total_score(*components)
    assert 0 <= total <= 100
    assert total == calc.total_score(attendance, lab, quiz2, quiz1, exam)


@pytest.mark.parametrize("component_index", range(len(SCORE_LIMITS)))
@given(components=VALID_COMPONENTS, candidate=st.integers(min_value=-5, max_value=60))
def test_total_score_obeys_each_component_range(component_index, components, candidate):
    values = list(components)
    values[component_index] = candidate
    if 0 <= candidate <= SCORE_LIMITS[component_index]:
        assert calc.total_score(*values) == sum(values)
    else:
        with pytest.raises(ValueError):
            calc.total_score(*values)
