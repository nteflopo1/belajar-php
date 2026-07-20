<?php
$conn = mysqli_connect("127.0.0.1", "root", "", "test_db");

if (!$conn) {
    die("Koneksi gagal: " . mysqli_connect_error());
}

if (isset($_GET["id"])) {
    $stmt = $conn->prepare("SELECT username FROM users WHERE id = ?");
    $stmt->bind_param("i", $_GET["id"]);
    $stmt->execute();
    $result = $stmt->get_result();

    if ($row = $result->fetch_assoc()) {
        echo "User: " . $row["username"];
    } else {
        echo "Data tidak ditemukan";
    }
    $stmt->close();
} else {
    echo "Silakan masukkan ID";
}

mysqli_close($conn);
?>
