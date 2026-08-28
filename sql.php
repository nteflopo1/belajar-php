<?php
include 'koneksi.php';

// Ambil parameter id dari URL secara langsung (rentan SQL Injection)
$id = isset($_GET['id']) ? $_GET['id'] : 1;

// Kueri langsung menggabungkan variabel tanpa disaring (vulnerable)
$query = "SELECT username, password FROM users WHERE id = $id";
$result = mysqli_query($conn, $query);

if ($result) {
    while ($row = mysqli_fetch_assoc($result)) {
        echo "User: " . $row['username'] . " | Password: " . $row['password'] . "<br>";
    }
} else {
    echo "Error: " . mysqli_error($conn);
}

mysqli_close($conn);
?>




