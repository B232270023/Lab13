import pytest

import calc


@pytest.mark.parametrize("lab", [-1, 60])
def test_lab_validation_raises_on_clearly_invalid_scores(lab):
    with pytest.raises(ValueError):
        calc.total_score(0, lab, 0, 0, 0)
