def kelilingPersegiPanjang(p, l):
    return 2 * (p + l);

def tampilkan_keliling(p, l):
    hasil = kelilingPersegiPanjang(p, l);
    print(f"Keliling persegi panjang dengan p={p} dan l={l} adalah {hasil}")


tampilkan_keliling(5, 10)
tampilkan_keliling(10, 5)