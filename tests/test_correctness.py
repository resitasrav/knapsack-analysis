"""Kaba kuvveti referans alan doğruluk testi için başlangıç şablonu."""

import unittest


class TestCorrectness(unittest.TestCase):
    """Küçük rastgele girdilerde çözümlerin karşılaştırılacağı testler."""

    @unittest.skip("Doğruluk testi, çözüm algoritmaları yazıldığında tamamlanacak.")
    def test_against_brute_force(self) -> None:
        """En az 100 rastgele girdide geçerliliği ve optimal değerleri sınar."""
        # TODO: n <= 20 olan örneklerde geri izleme ve iki DP sürümünü
        # kaba kuvvetle karşılaştır. Çözümlerin kapasiteyi ve 0/1 kuralını
        # karşıladığını doğrula. Açgözlü çözüm için optimal değer eşitliği arama.
        raise NotImplementedError("Otomatik doğruluk testi henüz uygulanmadı.")
