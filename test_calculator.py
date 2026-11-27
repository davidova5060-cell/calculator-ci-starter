import pytest
from calculator import Calculator

@pytest.fixture
def calc():
    return Calculator()

def test_add(calc):
    assert calc.add(2.0, 3.0) == 5.0
    assert calc.add(-1.0, 1.0) == 0.0

def test_subtract(calc):
    assert calc.subtract(5.0, 3.0) == 2.0
    assert calc.subtract(1.0, 5.0) == -4.0

def test_multiply(calc):
    assert calc.multiply(3.0, 3.0) == 9.0
    assert calc.multiply(-2.0, 4.0) == -8.0

def test_divide(calc):
    assert calc.divide(10.0, 2.0) == 5.0

def test_divide_by_zero(calc):
    with pytest.raises(ValueError):
        calc.divide(5.0, 0.0)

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
        
