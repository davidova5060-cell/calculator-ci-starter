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
    class Calculator:
    def add(self, a: float, b: float) -> float:
        """Возвращает сумму двух чисел."""
        return a + b

    def subtract(self, a: float, b: float) -> float:
        """Возвращает разность двух чисел (a - b)."""
        # ИСПРАВЛЕНО: правильный порядок
        return a - b 

    def multiply(self, a: float, b: float) -> float:
        """Возвращает произведение двух чисел."""
        # ИСПРАВЛЕНО: убран хардкод
        return a * b 

    def divide(self, a: float, b: float) -> float:
        """Возвращает частное от деления а на b.
        При делении на ноль должен выбрасывать ValueError.
        """
        # ИСПРАВЛЕНО: выбрасываем исключение
        if b == 0:
            raise ValueError("Деление на ноль недопустимо")
        return a / b
