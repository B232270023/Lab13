import pytest

from calc import gpa, letter_grade, scholarship, total_score


def test_letter_grade():
    # Boundary values
    assert letter_grade(100) == "A"
    assert letter_grade(89.99) == "B"
    assert letter_grade(79.99) == "C"
    assert letter_grade(69.99) == "D"
    assert letter_grade(0) == "F"

    # Edge cases
    with pytest.raises(ValueError):
        letter_grade(-1)
    with pytest.raises(ValueError):
        letter_grade(101)


def test_gpa():
    # Boundary values
    assert gpa([100, 100]) == 4.0
    assert gpa([89.99, 89.99]) == 3.0
    assert gpa([79.99, 79.99]) == 2.0
    assert gpa([69.99, 69.99]) == 1.0
    assert gpa([0, 0]) == 0.0

    # Edge cases
    with pytest.raises(ValueError):
        gpa([])
    with pytest.raises(ValueError):
        gpa([101])


def test_scholarship():
    # Boundary values
    assert scholarship(3.8, 15, False) == 100
    assert scholarship(3.4, 12, False) == 70
    assert scholarship(3.0, 10, False) == 50
    assert scholarship(0, 0, False) == 0
    assert scholarship(3.8, 15, True) == 0

    # Edge cases
    with pytest.raises(ValueError):
        scholarship(-1, 10, False)
    with pytest.raises(ValueError):
        scholarship(4.1, 10, False)
    with pytest.raises(ValueError):
        scholarship(3.8, -1, False)


def test_total_score():
    # Boundary values
    assert total_score(10, 40, 10, 10, 30) == 100

    # Edge cases
    with pytest.raises(ValueError):
        total_score(-1, 40, 10, 10, 30)
    with pytest.raises(ValueError):
        total_score(10, -1, 10, 10, 30)
    with pytest.raises(ValueError):
        total_score(10, 40, -1, 10, 30)
    with pytest.raises(ValueError):
        total_score(10, 40, 10, -1, 30)
    with pytest.raises(ValueError):
        total_score(10, 40, 10, 10, -1)
