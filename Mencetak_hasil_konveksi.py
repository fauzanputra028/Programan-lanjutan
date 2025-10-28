def konversi_celcius_ke_fahrenheit(c):
    return (9 / 5) * c + 32

def tampilkan_konversi(c):
    hasil = konversi_celcius_ke_fahrenheit(c)
    print(f'{c} = {hasil}f')


tampilkan_konversi(25)
tampilkan_konversi(100)

