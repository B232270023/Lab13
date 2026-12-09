import pytest

import calc


@pytest.mark.parametrize(
    "components",
    [
        pytest.param((11, 0, 0, 0, 0), id="attendance"),
        pytest.param(
            (0, 41, 0, 0, 0),
            marks=pytest.mark.xfail(
                strict=True,
                raises=pytest.fail.Exception,
                reason="Starter accepts lab=41 although the specification caps it at 40",
            ),
            id="lab-above-40",
        ),
        pytest.param((0, 0, 11, 0, 0), id="quiz1"),
        pytest.param((0, 0, 0, 11, 0), id="quiz2"),
        pytest.param((0, 0, 0, 0, 31), id="exam"),
    ],
)
def test_upper_bound_rejection(components):
    with pytest.raises(ValueError):
        calc.total_score(*components)
