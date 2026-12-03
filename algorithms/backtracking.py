"""Budamalı geri izleme çözümü için başlangıç şablonu."""

from models.item import Item
from models.result import Result


def solve(items: list[Item], capacity: int) -> Result:
    """Nesneleri ve kapasiteyi alır, en iyi geçerli seçimi döndürür.

    `items` benzersiz kimlikli nesneleri, `capacity` negatif olmayan
    tamsayı çanta kapasitesini belirtir. Sonuç seçim ile toplamları içerir.
    """
    # TODO: Kapasite ve kesirli sırt çantası üst sınırıyla budama yap.
    raise NotImplementedError("Budamalı geri izleme çözümü henüz uygulanmadı.")
