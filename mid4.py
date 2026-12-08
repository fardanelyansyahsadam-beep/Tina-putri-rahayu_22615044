# NIM  : [22615063]
# Nama : [Fardan elyansyah sadam]
# Soal 4 - Antrean Konsultasi Mahasiswa


def kelola_antrean(antrean, nama_baru, nama_prioritas):
    """Mengelola antrean sesuai urutan flowchart (tanpa loop)."""
    antrean.append(nama_baru)            # tambah di belakang
    antrean.insert(0, nama_prioritas)    # sisipkan di depan
    dilayani = antrean.pop(0)            # layani orang pertama

    print(f"{'Dilayani':<16}: {dilayani}")
    print(f"{'Sisa antrean':<16}: {antrean}")
    print(f"{'Jumlah tersisa':<16}: {len(antrean)}")
    print(f"{'Dua terdepan':<16}: {antrean[:2]}")


print("=== Uji A ===")
kelola_antrean(["Fardan", "Putri", "Rika"], "Rindra", "Rayhan")

print("\n=== Uji B ===")
kelola_antrean(["Susan", "Yahdil", "Hamid"], "Rais", "Adnan")