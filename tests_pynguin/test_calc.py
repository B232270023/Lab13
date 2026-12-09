#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_42 = calc_.gpa(scores=b">M")
    assert var_42 == pytest.approx(1.5, abs=0.01, rel=0.01)


def test_1():
    var_42 = calc_.gpa(scores=b">M")
    assert var_42 == pytest.approx(1.5, abs=0.01, rel=0.01)
    var_49 = calc_.scholarship(gpa_val=var_42, credits=var_42, has_violation=var_42)
    assert var_49 == 0
    with pytest.raises(ValueError):
        calc_.gpa(scores={False, -2432.55})


def test_2():
    var_42 = calc_.gpa(scores={3})
    assert var_42 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_74 = calc_.scholarship(gpa_val=3.4, credits=1984.16, has_violation=var_42)
    assert var_74 == 70


def test_3():
    with pytest.raises(ValueError):
        calc_.gpa(scores=None)


def test_4():
    var_42 = calc_.gpa(scores=(False,))
    assert var_42 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_60 = calc_.total_score(
        att=var_42, lab=var_42, quiz1=var_42, quiz2=var_42, exam=var_42
    )
    assert var_60 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_66 = calc_.scholarship(gpa_val=var_42, credits=var_42, has_violation=())
    assert var_66 == 0
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=-1231.51, credits=var_42, has_violation=calc_.scholarship
        )


def test_5():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"\x18\xf3o\xbd")


def test_6():
    var_42 = calc_.gpa(scores=b">M")
    assert var_42 == pytest.approx(1.5, abs=0.01, rel=0.01)
    var_49 = calc_.scholarship(
        gpa_val=var_42, credits=var_42, has_violation=lambda *args, **kwargs: "F"
    )
    assert var_49 == 0


def test_7():
    var_42 = calc_.gpa(scores=(False,))
    assert var_42 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_60 = calc_.total_score(
        att=var_42, lab=var_42, quiz1=var_42, quiz2=var_42, exam=var_42
    )
    assert var_60 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_66 = calc_.scholarship(gpa_val=3.4, credits=var_60, has_violation=var_42)
    assert var_66 == 50


def test_8():
    var_41 = float
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-1, lab=complex(667.3, -2264.39893), quiz1={}, quiz2="v", exam=var_41
        )


def test_9():
    with pytest.raises(ValueError):
        calc_.total_score(att=False, lab=-1727.2, quiz1={}, quiz2=set(), exam={})


def test_10():
    var_42 = calc_.gpa(scores=b"5[")
    assert var_42 == pytest.approx(2.0, abs=0.01, rel=0.01)
    var_54 = calc_.gpa(scores=(False, True, 3.4))
    assert var_54 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_55 = True
    var_56 = calc_.total_score(
        att=var_42, lab=var_54, quiz1=var_54, quiz2=var_42, exam=var_55
    )
    assert var_56 == pytest.approx(5.0, abs=0.01, rel=0.01)


def test_11():
    var_81 = int
    with pytest.raises(ValueError):
        calc_.total_score(att=331.56, lab=False, quiz1=[], quiz2="D", exam=var_81)


def test_12():
    var_69 = calc_.letter_grade
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=435, credits=var_69, has_violation=None)


def test_13():
    with pytest.raises(ValueError):
        calc_.total_score(att=True, lab=1875.52, quiz1=-1083, quiz2=False, exam={})


def test_14():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=True, lab=True, quiz1=1586, quiz2=[], exam=lambda *args, **kwargs: []
        )


def test_15():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"P\xac")


def test_16():
    var_42 = calc_.gpa(scores=b">M")
    assert var_42 == pytest.approx(1.5, abs=0.01, rel=0.01)
    var_49 = calc_.scholarship(gpa_val=var_42, credits=var_42, has_violation=None)
    assert var_49 == 0


def test_17():
    var_42 = calc_.gpa(scores=b">M")
    assert var_42 == pytest.approx(1.5, abs=0.01, rel=0.01)
    var_60 = calc_.total_score(
        att=var_42, lab=var_42, quiz1=var_42, quiz2=var_42, exam=var_42
    )
    assert var_60 == pytest.approx(7.5, abs=0.01, rel=0.01)
    var_66 = calc_.scholarship(gpa_val=var_42, credits=var_42, has_violation=())
    assert var_66 == 0
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=var_42, credits=-709, has_violation=var_60)


def test_18():
    var_42 = calc_.gpa(scores=b">M")
    assert var_42 == pytest.approx(1.5, abs=0.01, rel=0.01)
    var_60 = calc_.total_score(
        att=var_42, lab=var_42, quiz1=var_42, quiz2=var_42, exam=var_42
    )
    assert var_60 == pytest.approx(7.5, abs=0.01, rel=0.01)


def test_19():
    var_54 = calc_.gpa(scores=(False, True, 3.4))
    assert var_54 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_54,
            lab=var_54,
            quiz1=var_54,
            quiz2=-4184,
            exam=complex(-376.57, 973.0),
        )


def test_20():
    var_42 = calc_.gpa(scores=b"5[")
    assert var_42 == pytest.approx(2.0, abs=0.01, rel=0.01)
    var_54 = calc_.gpa(scores=(False, True, 3.4))
    assert var_54 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_55 = complex
    with pytest.raises(ValueError):
        calc_.total_score(att=var_42, lab=var_42, quiz1=-258.91, quiz2=abs, exam=var_55)


def test_21():
    var_42 = calc_.gpa(scores=b">M")
    assert var_42 == pytest.approx(1.5, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(att=var_42, lab=var_42, quiz1=var_42, quiz2=605, exam=var_42)


def test_22():
    var_42 = calc_.gpa(scores=b">M")
    assert var_42 == pytest.approx(1.5, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_42, lab=var_42, quiz1=var_42, quiz2=var_42, exam=245.31
        )


def test_23():
    var_42 = calc_.gpa(scores=(False,))
    assert var_42 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(att=var_42, lab=True, quiz1=var_42, quiz2=var_42, exam=-1877)
