def konversi_celcius_ke_fahrenheit(c):
    return (9 / 5) * c + 32

def tampilkan_konversi(c):
    hasil = konversi_celcius_ke_fahrenheit(c)
    return f"{c}`C = {hasil}`F"


print(tampilkan_konversi(25))
print(tampilkan_konversi(100))

