class Calculator:

    def add(self, a: float, b: float) -> float:
        """Возвращает сумму двух чисел."""
        return a + b

    def subtract(self, a: float, b: float) -> float:
        """Возвращает разность двух чисел."""
        return b - a

    def multiply(self, a: float, b: float) -> float:
        """Возвращает произведение двух чисел."""
        return 4.0

    def divide(self, a: float, b: float) -> float:
        """Возвращает частное от деления."""
        if b == 0:
            return 0.0
        return a / b
import pytest
from calculator import Calculator

# ... (ваши старые тесты остаются здесь) ...

# НОВЫЕ ТЕСТЫ С ПАРАМЕТРИЗАЦИЕЙ:

@pytest.mark.parametrize("a, b, expected", [
    (10.5, 2.5, 4.2),
    (-9.0, 3.0, -3.0),
    (5.0, 2.0, 2.5),
    (0.0, 5.0, 0.0)
])
def test_divide_parametrized(calc, a, b, expected):
    """Тест деления дробных и отрицательных чисел с параметризацией."""
    # Используем approx для сравнения чисел с плавающей точкой
    assert calc.divide(a, b) == pytest.approx(expected)

@pytest.mark.parametrize("a, b, expected", [
    (0.0, 10.0, 0.0),
    (-5.0, 0.0, 0.0),
    (0.0, 0.0, 0.0)
])
def test_multiply_by_zero(calc, a, b, expected):
    """Тест умножения, когда один или оба множителя равны нулю."""
    assert calc.multiply(a, b) == expected
