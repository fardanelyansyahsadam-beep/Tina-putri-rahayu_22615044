# NIM  : [22615063]
# Nama : [Fardan elyansyah sadam]
# Soal 2 - Nota Pembelian Paket Praktikum


def cetak_nota(produk, jumlah):
    """Menghitung dan mencetak nota pembelian sesuai flowchart."""
    nama, harga = produk          # unpacking tuple produk (nama, harga)

    # Validasi: harga tidak negatif, jumlah positif
    if harga < 0 or jumlah <= 0:
        print("Data tidak valid (harga tidak boleh negatif, jumlah harus positif)")
        return

    subtotal = harga * jumlah

    # Satu if-else: diskon 10% jika subtotal minimal Rp150.000
    if subtotal >= 150000:
        diskon = 0.10 * subtotal
    else:
        diskon = 0

    bayar = subtotal - diskon

    # Keluaran: nama rata kiri, angka rata kanan, 2 desimal
    print(f"{'Nama Paket':<10} : {nama:<15}")
    print(f"{'Jumlah':<10} : {jumlah:>15}")
    print(f"{'Harga':<10} : Rp{harga:>15,.2f}")
    print(f"{'Subtotal':<10} : Rp{subtotal:>15,.2f}")
    print(f"{'Diskon':<10} : Rp{diskon:>15,.2f}")
    print(f"{'Bayar':<10} : Rp{bayar:>15,.2f}")


print("=== Uji A ===")
cetak_nota(("Paket Kabel", 25000), 5)

print("\n=== Uji B ===")
cetak_nota(("Paket Kabel", 25000), 6)

print("\n=== Uji C ===")
cetak_nota(("Paket Sensor", 37500.50), 4)