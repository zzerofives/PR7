import pytest
from razminka.calc import summa, skidka, srednee


def test_summa():
    assert summa(8, 6) == 14


def test_zero():
    assert summa(17, 0) == 17


def test_skidka():
    assert skidka(1000, 10) == 900


def test_limit():
    with pytest.raises(ValueError):
        skidka(1000, 95)


def test_empty():
    with pytest.raises(ValueError):
        srednee([])


@pytest.mark.parametrize("data, answer", [
    ([5], 5), ([2, 4], 3),
    ([1, 2, 3, 4], 2.5), ([-2, 2], 0)
])
def test_srednee(data, answer):
    assert srednee(data) == answer
