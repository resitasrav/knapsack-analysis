"""Tekrarlanabilir deney girdileri için başlangıç şablonu."""

from typing import Literal

from models.item import Item


def generate_items(
    n: int,
    data_type: Literal["uncorrelated", "strongly_correlated"],
    *,
    seed: int,
) -> list[Item]:
    """`n` nesneyi istenen dağılım ve rastgelelik tohumu ile üretir.

    `data_type` ilişkisiz veya güçlü ilişkili girdi türünü seçer.
    `seed` aynı parametrelerle üretilen nesne listesini tekrarlanabilir kılar.
    """
    # TODO: Yerel rastgele sayı üreteci ile iki dağılımı ve benzersiz kimlikleri uygula.
    raise NotImplementedError("Rastgele veri üretimi henüz uygulanmadı.")
