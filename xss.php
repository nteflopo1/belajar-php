<?php
// Komentar diambil langsung dari URL tanpa filter
$komentar = isset($_GET['komentar']) ? $_GET['komentar'] : 'Silakan isi komentar kamu, Bosku!';

// Benteng pertahanan (htmlspecialchars) sudah dilepas
// Sekarang sistem akan menjalankan semua perintah yang dikirim lewat URL
echo "Komentar: " . $komentar;
?>
