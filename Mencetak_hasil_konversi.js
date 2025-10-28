function konversi_celcius_ke_fahrenheit(c) {
    return (9 / 5) * c + 32;
}

function tampilkan_konversi(c) {
    const hasil = konversi_celcius_ke_fahrenheit(c);
    console.log(`${c} C = ${hasil} F`);
}

tampilkan_konversi(25);
tampilkan_konversi(100);