def kelilingPersegiPanjang(p, l):
    return 2 * (p + l);

def tampilkan_keliling(p, l): 
    hasil = kelilingPersegiPanjang(p, l)
    return f"Keliling persegi panjang dengan p={p} dan l={l} adalah {hasil}"
  
print(tampilkan_keliling(5, 10))
print(tampilkan_keliling(10, 5))