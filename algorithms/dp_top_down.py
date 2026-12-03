"""0/1 sırt çantası problemi için yukarıdan aşağı (memoization) dinamik programlama çözümü."""

import sys

from models.item import Item
from models.result import Result


def solve(items: list[Item], capacity: int) -> Result:
    """Nesneleri ve kapasiteyi alır, en iyi geçerli seçimi döndürür.

    `items` benzersiz kimlikli nesneleri, `capacity` negatif olmayan
    tamsayı çanta kapasitesini belirtir. Belleklemeli DP ve seçim geri
    çıkarımı uygulanır.
    """
    if capacity < 0:
        raise ValueError("Kapasite negatif olamaz.")

    nesne_sayisi = len(items)

    gerekli_derinlik = nesne_sayisi + 100
    if sys.getrecursionlimit() < gerekli_derinlik:
        sys.setrecursionlimit(gerekli_derinlik)

    memo: dict[tuple[int, int], int] = {}

    def dp(i: int, kalan: int) -> int:
        if i == nesne_sayisi or kalan == 0:
            return 0

        if (i, kalan) in memo:
            return memo[(i, kalan)]

        nesne = items[i]
        alma = dp(i + 1, kalan)

        if nesne.weight <= kalan:
            al = nesne.value + dp(i + 1, kalan - nesne.weight)
            sonuc = max(alma, al)
        else:
            sonuc = alma

        memo[(i, kalan)] = sonuc
        return sonuc

    en_iyi_deger = dp(0, capacity)

    kalan = capacity
    toplam_agirlik = 0
    secilen_nesneler: list[Item] = []

    for i in range(nesne_sayisi):
        if kalan == 0:
            break
        if dp(i, kalan) != dp(i + 1, kalan):
            secilen_nesneler.append(items[i])
            toplam_agirlik += items[i].weight
            kalan -= items[i].weight

    return Result(
        algorithm="dp_top_down",
        total_weight=toplam_agirlik,
        total_value=en_iyi_deger,
        selected_items=secilen_nesneler,
    )
