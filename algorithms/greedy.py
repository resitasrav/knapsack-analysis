"""Açgözlü çözüm için başlangıç şablonu."""

from models.item import Item
from models.result import Result


def solve(items: list[Item], capacity: int) -> Result:
    """Nesneleri ve kapasiteyi alır, açgözlü seçimi döndürür.

    `items` benzersiz kimlikli nesneleri, `capacity` negatif olmayan
    tamsayı çanta kapasitesini belirtir. Sonuç seçim ile toplamları içerir.
    """
    # TODO: Değer/ağırlık oranına göre açgözlü seçimi uygula.
    raise NotImplementedError("Açgözlü çözüm henüz uygulanmadı.")
