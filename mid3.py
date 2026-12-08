# NIM  : [22615063]
# Nama : [Fardan elyansyah sadam]
# Soal 3 - Rekap Nilai Praktikum


def rekap_nilai(data):
    """Menghitung nilai akhir (60% tugas + 40% kuis) dengan satu loop."""
    total = 0

    print(f"{'Nama':<10}{'Tugas':>8}{'Kuis':>8}{'Akhir':>10}")
    print("-" * 36)

    # Satu loop untuk memproses semua tuple
    for nama, tugas, kuis in data:
        akhir = 0.60 * tugas + 0.40 * kuis
        total = total + akhir
        print(f"{nama:<10}{tugas:>8.2f}{kuis:>8.2f}{akhir:>10.2f}")

    # Setelah loop selesai: hitung rata-rata kelas
    rata = total / len(data)
    print("-" * 36)
    print(f"{'Rata-rata nilai akhir kelas':<26}{rata:>10.2f}")


print("=== Uji A ===")
rekap_nilai([("Ayu", 80, 90), ("Budi", 75, 85), ("Citra", 90, 88)])

print("\n=== Uji B ===")
rekap_nilai([("Dinda", 100, 90), ("Eko", 60, 70), ("Fani", 85, 75)])