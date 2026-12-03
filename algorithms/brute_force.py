"""0/1 sırt çantası problemi için kaba kuvvet (brute force) çözümü."""

from models.item import Item
from models.result import Result


def solve(items: list[Item], capacity: int) -> Result:
    """Nesneleri ve kapasiteyi alır, en iyi geçerli seçimi döndürür.

    `items` benzersiz kimlikli nesneleri, `capacity` negatif olmayan
    tamsayı çanta kapasitesini belirtir. Sonuç seçim ile toplamları içerir.
    """
    if capacity < 0:
        raise ValueError("Kapasite negatif olamaz.")

    en_iyi_deger = 0
    en_iyi_agirlik = 0
    en_iyi_nesneler: list[Item] = []

    nesne_sayisi = len(items)

    for maske in range(1 << nesne_sayisi):
        anlik_agirlik = 0
        anlik_deger = 0
        anlik_nesneler: list[Item] = []

        for i in range(nesne_sayisi):
            if maske & (1 << i):
                anlik_agirlik += items[i].weight
                anlik_deger += items[i].value
                anlik_nesneler.append(items[i])

        if anlik_agirlik <= capacity and anlik_deger > en_iyi_deger:
            en_iyi_deger = anlik_deger
            en_iyi_agirlik = anlik_agirlik
            en_iyi_nesneler = anlik_nesneler

    return Result(
        algorithm="brute_force",
        total_weight=en_iyi_agirlik,
        total_value=en_iyi_deger,
        selected_items=en_iyi_nesneler,
    )
