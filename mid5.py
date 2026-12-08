# NIM  : [ISI NIM ANDA]
# Nama : [ISI NAMA LENGKAP ANDA]
# Soal 5 - Arsip Peserta Praktikum

NAMA_FILE = "peserta_praktikum.txt"


def arsip_peserta(peserta_awal, peserta_baru):
    """Menulis, menambah, lalu membaca file peserta sesuai flowchart."""
    # Susun teks awal: satu nama per baris, termasuk '\n' setelah nama terakhir
    teks_awal = "\n".join(peserta_awal) + "\n"

    # Mode 'w': tulis tiga nama awal (file dimulai ulang)
    with open(NAMA_FILE, "w", encoding="utf-8") as f:
        f.write(teks_awal)

    # Mode 'a': tambahkan satu nama baru
    with open(NAMA_FILE, "a", encoding="utf-8") as f:
        f.write(peserta_baru + "\n")

    # Mode 'r': baca seluruh isi file lalu tampilkan
    with open(NAMA_FILE, "r", encoding="utf-8") as f:
        isi = f.read()

    print(isi, end="")


print("=== Uji A ===")
arsip_peserta(["Fardan", "Putri", "Susan"], "Rika")

print("\n=== Uji B ===")
arsip_peserta(["Susan", "Yahdil", "Hamid"], "Adnan")