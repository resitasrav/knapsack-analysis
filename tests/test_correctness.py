"""Kaba kuvveti referans alan otomatik doğruluk testleri."""

import random
import unittest

from algorithms import backtracking, brute_force, dp_bottom_up, dp_top_down, greedy
from models.item import Item
from models.result import Result
from utils.data_generator import generate_items

KESIN_ALGORITMALAR = (brute_force, backtracking, dp_top_down, dp_bottom_up)
TUM_ALGORITMALAR = (brute_force, greedy, backtracking, dp_top_down, dp_bottom_up)


class TestCorrectness(unittest.TestCase):
    """Küçük rastgele girdilerde ve uç durumlarda çözümleri doğrulayan testler."""

    def _gecerliligi_dogrula(
        self, sonuc: Result, items: list[Item], capacity: int
    ) -> None:
        self.assertLessEqual(sonuc.total_weight, capacity)
        self.assertEqual(
            sum(nesne.weight for nesne in sonuc.selected_items),
            sonuc.total_weight,
        )
        self.assertEqual(
            sum(nesne.value for nesne in sonuc.selected_items),
            sonuc.total_value,
        )

        secilen_idler = {nesne.id for nesne in sonuc.selected_items}
        self.assertEqual(len(secilen_idler), len(sonuc.selected_items))

        for nesne in sonuc.selected_items:
            self.assertIn(nesne, items)

    def test_uc_durumlar_ve_karsi_ornek(self) -> None:
        ornek_nesneler = [
            Item(id=1, weight=6, value=60),
            Item(id=2, weight=5, value=45),
            Item(id=3, weight=5, value=45),
        ]

        for algoritma in TUM_ALGORITMALAR:
            bos_sonuc = algoritma.solve([], 10)
            self._gecerliligi_dogrula(bos_sonuc, [], 10)
            self.assertEqual(bos_sonuc.total_value, 0)
            self.assertEqual(bos_sonuc.total_weight, 0)
            self.assertEqual(bos_sonuc.selected_items, [])

            sifir_kapasite = algoritma.solve(ornek_nesneler, 0)
            self._gecerliligi_dogrula(sifir_kapasite, ornek_nesneler, 0)
            self.assertEqual(sifir_kapasite.total_value, 0)
            self.assertEqual(sifir_kapasite.total_weight, 0)

            with self.assertRaises(ValueError):
                algoritma.solve(ornek_nesneler, -1)

        for algoritma in KESIN_ALGORITMALAR:
            sonuc = algoritma.solve(ornek_nesneler, 10)
            self._gecerliligi_dogrula(sonuc, ornek_nesneler, 10)
            self.assertEqual(sonuc.total_value, 90)

        greedy_sonuc = greedy.solve(ornek_nesneler, 10)
        self._gecerliligi_dogrula(greedy_sonuc, ornek_nesneler, 10)
        self.assertEqual(greedy_sonuc.total_value, 60)
        self.assertLess(greedy_sonuc.total_value, 90)

    def test_against_brute_force(self) -> None:
        rng = random.Random(2026)
        test_senaryolari: list[tuple[int, str, int]] = []

        for veri_turu in ("uncorrelated", "strongly_correlated"):
            for _ in range(50):
                n = rng.randint(1, 15)
                tohum = rng.randint(1, 1_000_000)
                test_senaryolari.append((n, veri_turu, tohum))

        test_senaryolari.append((20, "uncorrelated", 999_001))
        test_senaryolari.append((20, "strongly_correlated", 999_002))

        for n, veri_turu, tohum in test_senaryolari:
            nesneler = generate_items(n, veri_turu, seed=tohum)
            toplam_agirlik = sum(nesne.weight for nesne in nesneler)
            kapasite = rng.randint(0, toplam_agirlik + 20)

            ref = brute_force.solve(nesneler, kapasite)
            self._gecerliligi_dogrula(ref, nesneler, kapasite)

            for algoritma in (backtracking, dp_top_down, dp_bottom_up):
                sonuc = algoritma.solve(nesneler, kapasite)
                self._gecerliligi_dogrula(sonuc, nesneler, kapasite)
                self.assertEqual(sonuc.total_value, ref.total_value)

            greedy_sonuc = greedy.solve(nesneler, kapasite)
            self._gecerliligi_dogrula(greedy_sonuc, nesneler, kapasite)
            self.assertLessEqual(greedy_sonuc.total_value, ref.total_value)


if __name__ == "__main__":
    unittest.main()
