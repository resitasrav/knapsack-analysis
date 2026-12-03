"""Çalışma süresi ve çözüm kalitesi ölçümleri."""

import time
from collections.abc import Callable

from models.item import Item
from models.result import Result


def measure_runtime(
    solver: Callable[[list[Item], int], Result],
    items: list[Item],
    capacity: int,
) -> tuple[Result, int]:
    """Çözücüyü verilen nesne ve kapasiteyle çalıştırır.

    Çözüm sonucunu ve çözücü çağrısının nanosaniye cinsinden süresini döndürür.
    """
    baslangic = time.perf_counter_ns()
    sonuc = solver(items, capacity)
    sure_ns = time.perf_counter_ns() - baslangic
    return sonuc, sure_ns


def greedy_deviation_percent(optimal_value: int, greedy_value: int) -> float:
    """En iyi değer ve açgözlü değeri alır, aradaki yüzde sapmayı döndürür."""
    if optimal_value < 0 or greedy_value < 0:
        raise ValueError("Değerler negatif olamaz.")

    if optimal_value == 0:
        return 0.0

    return ((optimal_value - greedy_value) / optimal_value) * 100.0
