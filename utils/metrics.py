"""Çalışma süresi ve çözüm kalitesi ölçümleri için şablonlar."""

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
    # TODO: Çözücü çağrısını time.perf_counter_ns ile ölç.
    raise NotImplementedError("Çalışma süresi ölçümü henüz uygulanmadı.")


def greedy_deviation_percent(optimal_value: int, greedy_value: int) -> float:
    """En iyi değer ve açgözlü değeri alır, aradaki yüzde sapmayı döndürür."""
    # TODO: Yüzde sapmayı hesapla ve optimal değerin sıfır olduğu durumu ele al.
    raise NotImplementedError("Yüzde sapma ölçümü henüz uygulanmadı.")
