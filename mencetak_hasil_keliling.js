function kelilingPersegiPanjang(p, l) {
    return 2 * (p + l);
}

function tampilkan_keliling(p, l) {
    const hasil = kelilingPersegiPanjang(p, l);
    console.log(`Keliling persegi panjang dengan p=${p} dan l=${l} adalah ${hasil}`);
}

tampilkan_keliling(5, 10);
tampilkan_keliling(10, 5);