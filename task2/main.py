from typing import List, Dict
from dataclasses import dataclass


@dataclass
class PrintJob:
    id: str
    volume: float
    priority: int
    print_time: int


@dataclass
class PrinterConstraints:
    max_volume: float
    max_items: int


def optimize_printing(print_jobs: List[Dict], constraints: Dict) -> Dict:
    """
    Оптимізує чергу 3D-друку згідно з пріоритетами та обмеженнями принтера

    Args:
        print_jobs: Список завдань на друк
        constraints: Обмеження принтера

    Returns:
        Dict з порядком друку та загальним часом
    """
    # Конвертуємо словники в об'єкти PrintJob для зручності
    jobs = [PrintJob(**job) for job in print_jobs]

    # Отримуємо обмеження принтера
    max_volume = constraints["max_volume"]
    max_items = constraints["max_items"]

    # Сортуємо завдання тільки за пріоритетом (1 - найвищий),
    # зберігаючи оригінальний порядок при однаковому пріоритеті (stable sort)
    jobs.sort(key=lambda x: x.priority)

    print_order = []
    total_time = 0
    remaining_jobs = jobs.copy()

    while remaining_jobs:
        # Жадібний підхід: формуємо групу для друку
        current_batch = []
        current_volume = 0
        batch_time = 0

        # Пробуємо додати завдання до поточної групи
        i = 0
        while i < len(remaining_jobs):
            job = remaining_jobs[i]

            # Перевіряємо, чи можемо додати це завдання до групи
            if (
                len(current_batch) < max_items
                and current_volume + job.volume <= max_volume
            ):

                current_batch.append(job)
                current_volume += job.volume
                # Час друку групи = максимальний час серед завдань групи
                batch_time = max(batch_time, job.print_time)
                remaining_jobs.pop(i)
            else:
                i += 1

            # Якщо досягли максимальної кількості елементів, припиняємо
            if len(current_batch) >= max_items:
                break

        # Якщо не змогли додати жодне завдання (наприклад, об'єм перевищує max_volume)
        if not current_batch and remaining_jobs:
            # Друкуємо найпріоритетніше завдання окремо
            job = remaining_jobs.pop(0)
            current_batch.append(job)
            batch_time = job.print_time

        # Додаємо ID завдань з групи до порядку друку
        for job in current_batch:
            print_order.append(job.id)

        # Додаємо час групи до загального часу
        total_time += batch_time

    return {"print_order": print_order, "total_time": total_time}


# Тестування
def test_printing_optimization():
    # Тест 1: Моделі однакового пріоритету
    test1_jobs = [
        {"id": "M1", "volume": 100, "priority": 1, "print_time": 120},
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},
        {"id": "M3", "volume": 120, "priority": 1, "print_time": 150},
    ]

    # Тест 2: Моделі різних пріоритетів
    test2_jobs = [
        {"id": "M1", "volume": 100, "priority": 2, "print_time": 120},  # лабораторна
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},  # дипломна
        {
            "id": "M3",
            "volume": 120,
            "priority": 3,
            "print_time": 150,
        },  # особистий проєкт
    ]

    # Тест 3: Перевищення обмежень об'єму
    test3_jobs = [
        {"id": "M1", "volume": 250, "priority": 1, "print_time": 180},
        {"id": "M2", "volume": 200, "priority": 1, "print_time": 150},
        {"id": "M3", "volume": 180, "priority": 2, "print_time": 120},
    ]

    constraints = {"max_volume": 300, "max_items": 2}

    print("Тест 1 (однаковий пріоритет):")
    result1 = optimize_printing(test1_jobs, constraints)
    print(f"Порядок друку: {result1['print_order']}")
    print(f"Загальний час: {result1['total_time']} хвилин")

    print("")
    print("Тест 2 (різні пріоритети):")
    result2 = optimize_printing(test2_jobs, constraints)
    print(f"Порядок друку: {result2['print_order']}")
    print(f"Загальний час: {result2['total_time']} хвилин")

    print("")
    print("Тест 3 (перевищення обмежень):")
    result3 = optimize_printing(test3_jobs, constraints)
    print(f"Порядок друку: {result3['print_order']}")
    print(f"Загальний час: {result3['total_time']} хвилин")


if __name__ == "__main__":
    test_printing_optimization()
