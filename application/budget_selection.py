"""Bütçe kısıtlı robotik komponent seçimi için başlangıç şablonu."""

from pathlib import Path

from models.result import Result


def compare_selections(components_path: Path, budget_kurus: int) -> tuple[Result, Result]:
    """Komponent CSV yolunu ve kuruş cinsinden tamsayı bütçeyi alır.

    Sırasıyla açgözlü çözümü ve en iyi çözümü döndürür.
    """
    # TODO: Gerçek fiyatları kuruşa dönüştür ve iki çözümü aynı bütçeyle karşılaştır.
    raise NotImplementedError("Bütçe kısıtlı komponent seçimi henüz uygulanmadı.")
