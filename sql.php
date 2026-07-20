<?php
include 'koneksi.php';
$id = $_GET['id'];
// Inilah celah SQL Injection-nya! Tidak ada filter sama sekali.
$result = mysqli_query($conn, "SELECT * FROM user WHERE id = $id");
$row = mysqli_fetch_assoc($result);
echo "User: " . $row['username'] . "<br>";
echo "Password: " . $row['password'];
?>
