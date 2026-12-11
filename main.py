"""0/1 sırt çantası projesinin giriş noktası."""


def main() -> None:
    """Projenin özet durumunu ve çalıştırma komutlarını gösterir."""
    print("0/1 Sırt Çantası Problemi — Algoritma Analizi Projesi")
    print("Durum: Beş algoritma, testler, deneyler, grafikler ve robotik uygulama hazır.")
    print()
    print("Çalıştırma komutları (knapsack-analysis dizininden):")
    print("  - Canlı sunum menüsü         : .\\canli_demo.bat  (veya python canli_demo.py)")
    print("  - Otomatik doğruluk testleri : python -m unittest discover -v")
    print("  - El örnekleri karşılaştırma : python deneme.py")
    print("  - Performans deneyleri (CSV) : python -m experiments.benchmark")
    print("  - Grafikler ve oran tabloları: python -m experiments.plot_results")
    print("  - Robotik komponent seçimi   : python -m application.budget_selection")


if __name__ == "__main__":
    main()
