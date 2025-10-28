function kelilingPersegiPanjang(p, l) {
    return 2 * (p + l);
}

function tampilkan_keliling(p, l) {
    const hasil = kelilingPersegiPanjang(p, l);
    return `Keliling persegi panjang dengan p=${p} dan l=${l} adalah ${hasil}`;  
}

console.log(tampilkan_keliling(5, 10));
console.log(tampilkan_keliling(10, 5));