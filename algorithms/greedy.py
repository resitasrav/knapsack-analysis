"""0/1 sırt çantası problemi için açgözlü (greedy) çözüm."""

from models.item import Item
from models.result import Result


def solve(items: list[Item], capacity: int) -> Result:
    """Nesneleri ve kapasiteyi alır, değer/ağırlık oranına göre açgözlü seçimi döndürür.

    `items` benzersiz kimlikli nesneleri, `capacity` negatif olmayan
    tamsayı çanta kapasitesini belirtir. Sonuç seçim ile toplamları içerir.
    """
    if capacity < 0:
        raise ValueError("Kapasite negatif olamaz.")

    sirali_nesneler = sorted(
        items,
        key=lambda item: item.value / item.weight,
        reverse=True,
    )

    toplam_agirlik = 0
    toplam_deger = 0
    secilen_nesneler: list[Item] = []

    for item in sirali_nesneler:
        if toplam_agirlik + item.weight <= capacity:
            toplam_agirlik += item.weight
            toplam_deger += item.value
            secilen_nesneler.append(item)

    return Result(
        algorithm="greedy",
        total_weight=toplam_agirlik,
        total_value=toplam_deger,
        selected_items=secilen_nesneler,
    )
