"""
Модуль для решения квадратного уравнения вида ax² + bx + c = 0.

Версия:    1.0.0
Автор:     Кленов К.А. 
Дата:      2024-06-01
"""

import math
from typing import Optional, Tuple


# ---------------------------------------------------------------------------
# Константы
# ---------------------------------------------------------------------------
EPSILON = 1e-9  # Погрешность для сравнения вещественных чисел с нулём


def discriminant(coefficient_a: float,
                 coefficient_b: float,
                 coefficient_c: float) -> float:
    """
    Вычисляет дискриминант квадратного уравнения.

    Формула: D = b² - 4ac

    Args:
        coefficient_a (float): Коэффициент при x² (не должен быть равен 0).
        coefficient_b (float): Коэффициент при x.
        coefficient_c (float): Свободный член уравнения.

    Returns:
        float: Значение дискриминанта.
    """
    return coefficient_b ** 2 - 4 * coefficient_a * coefficient_c


def solve_quadratic(coefficient_a: float,
                    coefficient_b: float,
                    coefficient_c: float) -> Tuple[str, Optional[float], Optional[float]]:
    """
    Решает квадратное уравнение ax² + bx + c = 0.

    Args:
        coefficient_a (float): Коэффициент при x².
        coefficient_b (float): Коэффициент при x.
        coefficient_c (float): Свободный член уравнения.

    Returns:
        Tuple[str, Optional[float], Optional[float]]:
            - Строка с описанием результата.
            - Первый корень (или None).
            - Второй корень (или None).

    Raises:
        ValueError: Если коэффициент 'a' равен нулю (уравнение не является квадратным).
    """
    # Проверяем, что уравнение действительно квадратное
    if abs(coefficient_a) < EPSILON:
        raise ValueError("Коэффициент 'a' не может быть равен нулю — это не квадратное уравнение.")

    discrim = discriminant(coefficient_a, coefficient_b, coefficient_c)

    # Случай 1: дискриминант отрицателен — действительных корней нет
    if discrim < -EPSILON:
        return "Уравнение не имеет действительных корней.", None, None

    # Случай 2: дискриминант равен нулю — один корень (кратный)
    if abs(discrim) <= EPSILON:
        root = -coefficient_b / (2 * coefficient_a)
        return "Уравнение имеет один корень (кратный).", root, root

    # Случай 3: дискриминант положителен — два различных действительных корня
    sqrt_discrim = math.sqrt(discrim)
    first_root = (-coefficient_b + sqrt_discrim) / (2 * coefficient_a)
    second_root = (-coefficient_b - sqrt_discrim) / (2 * coefficient_a)
    return "Уравнение имеет два различных действительных корня.", first_root, second_root


def format_result(status: str,
                  first_root: Optional[float],
                  second_root: Optional[float]) -> str:
    """
    Форматирует результат решения в читаемую строку.

    Args:
        status (str): Текстовое описание результата.
        first_root (Optional[float]): Первый корень.
        second_root (Optional[float]): Второй корень.

    Returns:
        str: Отформатированная строка с результатом.
    """
    if first_root is None:
        return status

    if abs(first_root - second_root) < EPSILON:
        return f"{status} x = {first_root:.4f}"

    return f"{status} x₁ = {first_root:.4f}, x₂ = {second_root:.4f}"


def main() -> None:
    """
    Точка входа: запрашивает коэффициенты у пользователя
    и выводит решение квадратного уравнения.
    """
    print("Решение квадратного уравнения ax² + bx + c = 0\n")

    # Чтение коэффициентов с обработкой ошибок ввода
    try:
        a = float(input("Введите коэффициент a: "))
        b = float(input("Введите коэффициент b: "))
        c = float(input("Введите коэффициент c: "))
    except ValueError:
        print("Ошибка: коэффициенты должны быть числами.")
        return

    try:
        status, root1, root2 = solve_quadratic(a, b, c)
    except ValueError as error:
        print(f"Ошибка: {error}")
        return

    print(format_result(status, root1, root2))


# Запуск программы
if __name__ == "__main__":
    main()


# ===========================================================================
# TODO / FIXME
# ===========================================================================
# TODO: Добавить поддержку комплексных корней (при D < 0).
# TODO: Реализовать пакетную обработку уравнений из CSV-файла.
# TODO: Покрыть функции юнит-тестами (pytest).
# FIXME: Проверка `abs(coefficient_a) < EPSILON` может некорректно работать
#        для очень маленьких, но валидных коэффициентов — уточнить порог.
# FIXME: Обработать случай переполнения при возведении в квадрат больших чисел.