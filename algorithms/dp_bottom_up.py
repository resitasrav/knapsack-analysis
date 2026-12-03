"""0/1 sırt çantası problemi için aşağıdan yukarı (tabulation) dinamik programlama çözümü."""

from models.item import Item
from models.result import Result


def solve(items: list[Item], capacity: int) -> Result:
    """Nesneleri ve kapasiteyi alır, en iyi geçerli seçimi döndürür.

    `items` benzersiz kimlikli nesneleri, `capacity` negatif olmayan
    tamsayı çanta kapasitesini belirtir. Tablolu DP ve seçim geri çıkarımı
    uygulanır.
    """
    if capacity < 0:
        raise ValueError("Kapasite negatif olamaz.")

    nesne_sayisi = len(items)
    dp = [[0] * (capacity + 1) for _ in range(nesne_sayisi + 1)]

    for i in range(1, nesne_sayisi + 1):
        nesne = items[i - 1]
        for w in range(1, capacity + 1):
            if nesne.weight <= w:
                alma = dp[i - 1][w]
                al = nesne.value + dp[i - 1][w - nesne.weight]
                dp[i][w] = max(alma, al)
            else:
                dp[i][w] = dp[i - 1][w]

    w = capacity
    toplam_agirlik = 0
    secilen_nesneler: list[Item] = []

    for i in range(nesne_sayisi, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            nesne = items[i - 1]
            secilen_nesneler.append(nesne)
            toplam_agirlik += nesne.weight
            w -= nesne.weight

    secilen_nesneler.reverse()

    return Result(
        algorithm="dp_bottom_up",
        total_weight=toplam_agirlik,
        total_value=dp[nesne_sayisi][capacity],
        selected_items=secilen_nesneler,
    )
