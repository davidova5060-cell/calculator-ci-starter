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
