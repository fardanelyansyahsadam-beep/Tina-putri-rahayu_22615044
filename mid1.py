# NIM  : [22615044]
# Nama : [Tina putri rahayu]
# Soal 1 - Kartu Peserta Praktikum


def buat_kartu(nama, nim, kelas):
    """Membuat dan menampilkan kartu peserta sesuai flowchart."""
    # Validasi: NIM minimal 3 karakter dan tanpa spasi
    if len(nim) < 3 or " " in nim:
        print("NIM tidak valid (minimal 3 karakter dan tanpa spasi)")
        return

    # Proses: bersihkan spasi di awal/akhir, ubah huruf
    nama = nama.strip().title()
    kelas = kelas.strip().upper()

    # Proses: bentuk kode peserta = kelas + "-" + 3 karakter terakhir NIM
    kode = kelas + "-" + nim[-3:]

    # Keluaran: label dibuat sejajar dengan lebar 12 karakter
    print(f"{'Nama':<12}: {nama}")
    print(f"{'NIM':<12}: {nim}")
    print(f"{'Kelas':<12}: {kelas}")
    print(f"{'Kode Peserta':<12}: {kode}")


# Data uji A
print("=== Uji A ===")
buat_kartu(" Tina putri rahayu ", "22615044", " sti-b ")

# Data uji B
print("\n=== Uji B ===")
buat_kartu(" Tina putri rahayu ", "22615044", " sti-b ")