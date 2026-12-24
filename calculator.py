"""Калькулятор стоимости пиццы за квадратный сантиметр.

Учебный пример для практической работы №5 «Организация репозитория в GitHub».
Повторяет логику калькулятора Pizza Size Calculator, в котором в ПР №4 был
найден дефект: при диаметре, равном удвоенной ширине корочки, выводилось Infinity.
"""
import math


def pizza_area(diameter_cm: float, crust_cm: float = 0.0, count_crust: bool = True) -> float:
    """Площадь пиццы (см²). Если корочка не учитывается, вычитаем её из радиуса."""
    if diameter_cm <= 0:
        raise ValueError("Диаметр должен быть положительным")
    if crust_cm < 0:
        raise ValueError("Ширина корочки не может быть отрицательной")
    radius = diameter_cm / 2
    if not count_crust:
        radius -= crust_cm
    if radius <= 0:
        raise ValueError("Корочка шире пиццы: площадь начинки равна нулю")
    return math.pi * radius ** 2


def price_per_cm2(price: float, diameter_cm: float, crust_cm: float = 0.0, count_crust: bool = True) -> float:
    """Стоимость одного квадратного сантиметра пиццы."""
    if price < 0:
        raise ValueError("Цена не может быть отрицательной")
    return price / pizza_area(diameter_cm, crust_cm, count_crust)


if __name__ == "__main__":
    print(f"{price_per_cm2(10, 30):.4f} EUR/см²")
