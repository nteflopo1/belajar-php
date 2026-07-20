<?php
// Kita pura-pura saja sudah konek, kita fokus ke prepare-nya
$stok_id = 1;

// Ini adalah contoh bagaimana kita memisahkan teks query dengan datanya
$sql = "SELECT stok FROM barang WHERE id = ?";

// Di sini kita simulasi, bukan konek ke database asli
echo "Query yang disiapkan: " . $sql . "\n";
echo "Data yang akan dimasukkan: " . $stok_id . "\n";
echo "Tipe data yang digunakan: i (integer)\n";
?>
