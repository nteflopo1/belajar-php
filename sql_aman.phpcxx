<?php
include 'koneksi.php';

// Ambil parameter id, berikan nilai default 1 jika kosong
$id = isset($_GET['id']) ? $_GET['id'] : 1;

// Menggunakan Prepared Statement dengan tanda tanya (?) sebagai placeholder
$stmt = mysqli_prepare($conn, "SELECT username, password FROM users WHERE id = ?");

if ($stmt) {
    // Bind parameter: "i" berarti tipenya integer
    mysqli_stmt_bind_param($stmt, "i", $id);
    
    // Eksekusi kueri yang aman
    mysqli_stmt_execute($stmt);
    
    $result = mysqli_stmt_get_result($stmt);
    $row = mysqli_fetch_assoc($result);

    if ($row) {
        // Gunakan htmlspecialchars untuk mencegah XSS dasar
        echo "User: " . htmlspecialchars($row['username']) . "<br>";
        echo "Password: " . htmlspecialchars($row['password']);
    } else {
        echo "Data tidak ditemukan.";
    }

    mysqli_stmt_close($stmt);
} else {
    echo "Terjadi kesalahan pada kueri: " . mysqli_error($conn);
}

mysqli_close($conn);
?>
