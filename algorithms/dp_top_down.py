"""Yukarıdan aşağı dinamik programlama için başlangıç şablonu."""

from models.item import Item
from models.result import Result


def solve(items: list[Item], capacity: int) -> Result:
    """Nesneleri ve kapasiteyi alır, en iyi geçerli seçimi döndürür.

    `items` benzersiz kimlikli nesneleri, `capacity` negatif olmayan
    tamsayı çanta kapasitesini belirtir. Sonuç seçim ile toplamları içerir.
    """
    # TODO: Belleklemeli çözümü ve seçilen nesnelerin geri çıkarımını uygula.
    raise NotImplementedError("Yukarıdan aşağı DP henüz uygulanmadı.")
