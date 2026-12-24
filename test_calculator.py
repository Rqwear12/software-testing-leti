"""Автотесты (pytest) для calculator.py.

Запуск: pip install pytest && pytest -v
"""
import math
import pytest

from calculator import pizza_area, price_per_cm2


def test_area_with_crust():
    assert pizza_area(30) == pytest.approx(math.pi * 15 ** 2)


def test_area_without_crust():
    assert pizza_area(30, crust_cm=2, count_crust=False) == pytest.approx(math.pi * 13 ** 2)


def test_price_per_cm2_positive():
    assert price_per_cm2(10, 30) == pytest.approx(0.0141, abs=1e-4)


@pytest.mark.parametrize("diameter, crust", [(4, 2), (3, 2)])
def test_zero_filling_area_raises_error(diameter, crust):
    """Дефект из ПР №4: вместо Infinity должна быть понятная ошибка."""
    with pytest.raises(ValueError):
        price_per_cm2(10, diameter, crust, count_crust=False)


@pytest.mark.parametrize("diameter", [0, -30])
def test_non_positive_diameter(diameter):
    with pytest.raises(ValueError):
        pizza_area(diameter)


def test_negative_price():
    with pytest.raises(ValueError):
        price_per_cm2(-5, 25)
