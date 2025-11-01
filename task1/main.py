from typing import Tuple, List


def find_min_max(arr: List[int | float]) -> Tuple[int | float, int | float]:
    """
    Знаходить мінімальний та максимальний елементи в масиві
    за методом "розділяй і володарюй"

    Args:
        arr: Масив чисел довільної довжини

    Returns:
        Tuple[min, max]: Кортеж з мінімальним та максимальним значеннями

    Складність: O(n) - кожен елемент обробляється один раз
    """
    # Базові випадки
    n = len(arr)

    if n == 0:
        raise ValueError("Масив не може бути порожнім")

    # Один елемент
    if n == 1:
        return (arr[0], arr[0])

    # Два елементи
    if n == 2:
        if arr[0] < arr[1]:
            return (arr[0], arr[1])
        else:
            return (arr[1], arr[0])

    # Розділяємо масив навпіл
    mid = n // 2
    left_min, left_max = find_min_max(arr[:mid])
    right_min, right_max = find_min_max(arr[mid:])

    # Об'єднуємо результати
    overall_min = min(left_min, right_min)
    overall_max = max(left_max, right_max)

    return (overall_min, overall_max)


def test_find_min_max():
    """Тестування функції find_min_max"""

    # Тест 1: Звичайний масив
    test1 = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5]
    min_val, max_val = find_min_max(test1)
    print(f"Тест 1: {test1}")
    print(f"Мінімум: {min_val}, Максимум: {max_val}")
    assert min_val == 1 and max_val == 9, "Тест 1 провалено"
    print("✓ Тест 1 пройдено\n")

    # Тест 2: Масив з одним елементом
    test2 = [42]
    min_val, max_val = find_min_max(test2)
    print(f"Тест 2: {test2}")
    print(f"Мінімум: {min_val}, Максимум: {max_val}")
    assert min_val == 42 and max_val == 42, "Тест 2 провалено"
    print("✓ Тест 2 пройдено\n")

    # Тест 3: Масив з двома елементами
    test3 = [10, 5]
    min_val, max_val = find_min_max(test3)
    print(f"Тест 3: {test3}")
    print(f"Мінімум: {min_val}, Максимум: {max_val}")
    assert min_val == 5 and max_val == 10, "Тест 3 провалено"
    print("✓ Тест 3 пройдено\n")

    # Тест 4: Масив з від'ємними числами
    test4 = [-5, -1, -10, 3, 7, -2]
    min_val, max_val = find_min_max(test4)
    print(f"Тест 4: {test4}")
    print(f"Мінімум: {min_val}, Максимум: {max_val}")
    assert min_val == -10 and max_val == 7, "Тест 4 провалено"
    print("✓ Тест 4 пройдено\n")

    # Тест 5: Масив з однаковими елементами
    test5 = [5, 5, 5, 5, 5]
    min_val, max_val = find_min_max(test5)
    print(f"Тест 5: {test5}")
    print(f"Мінімум: {min_val}, Максимум: {max_val}")
    assert min_val == 5 and max_val == 5, "Тест 5 провалено"
    print("✓ Тест 5 пройдено\n")

    # Тест 6: Великий масив
    test6 = list(range(100, 0, -1))  # [100, 99, 98, ..., 2, 1]
    min_val, max_val = find_min_max(test6)
    print(f"Тест 6: Масив від 100 до 1 (100 елементів)")
    print(f"Мінімум: {min_val}, Максимум: {max_val}")
    assert min_val == 1 and max_val == 100, "Тест 6 провалено"
    print("✓ Тест 6 пройдено\n")

    # Тест 7: Масив з дробовими числами
    test7 = [3.14, 2.71, 1.41, 1.73, 2.23]
    min_val, max_val = find_min_max(test7)
    print(f"Тест 7: {test7}")
    print(f"Мінімум: {min_val}, Максимум: {max_val}")
    assert min_val == 1.41 and max_val == 3.14, "Тест 7 провалено"
    print("✓ Тест 7 пройдено\n")

    print("=" * 50)
    print("Всі тести пройдено успішно! ✓")
    print("=" * 50)


if __name__ == "__main__":
    test_find_min_max()
