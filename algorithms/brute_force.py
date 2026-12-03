"""Kaba kuvvet çözümü için başlangıç şablonu."""

from models.item import Item
from models.result import Result


def solve(items: list[Item], capacity: int) -> Result:
    """Nesneleri ve kapasiteyi alır, en iyi geçerli seçimi döndürür.

    `items` benzersiz kimlikli nesneleri, `capacity` negatif olmayan
    tamsayı çanta kapasitesini belirtir. Sonuç seçim ile toplamları içerir.
    """
    # TODO: Tüm alt kümeleri değerlendir ve kapasiteye uyan en iyi seçimi bul.
    raise NotImplementedError("Kaba kuvvet çözümü henüz uygulanmadı.")
