-- retail_db (2).sql
-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Waktu pembuatan: 06 Okt 2025 pada 06.17
-- Versi server: 10.4.32-MariaDB
-- Versi PHP: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `retail_db`
--

-- --------------------------------------------------------

--
-- Struktur dari tabel `admin_users`
--

CREATE TABLE `admin_users` (
  `admin_id` int(11) NOT NULL,
  `full_name` varchar(100) DEFAULT NULL,
  `username` varchar(50) NOT NULL,
  `email` varchar(100) NOT NULL,
  `password_hash` varchar(255) NOT NULL,
  `created_at` datetime DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data untuk tabel `admin_users`
--

INSERT INTO `admin_users` (`admin_id`, `full_name`, `username`, `email`, `password_hash`, `created_at`) VALUES
(1, 'ikan', 'ikan', 'nala@gmail.com', 'scrypt:32768:8:1$WtQmLUyqhfvzIEdC$64dda31d0061b77f2d29e7f29ba5d32e47d6ec10274a4d43aa05b78aa37db2e38c5f64978eed3cf36a840f6bb45fa5aae77fdabf297315973237683348a288a6', '2025-10-05 22:54:35');

-- --------------------------------------------------------

--
-- Struktur dari tabel `kasir_users`
--

CREATE TABLE `kasir_users` (
  `kasir_id` int(11) NOT NULL,
  `full_name` varchar(100) DEFAULT NULL,
  `username` varchar(50) NOT NULL,
  `email` varchar(100) NOT NULL,
  `password_hash` varchar(255) NOT NULL,
  `created_at` datetime DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data untuk tabel `kasir_users`
--

INSERT INTO `kasir_users` (`kasir_id`, `full_name`, `username`, `email`, `password_hash`, `created_at`) VALUES
(1, 'ikan', 'ikan', 'nala@gmail.com', 'scrypt:32768:8:1$k2PkAGDJ8kjzg0Ah$bade6954739a0c74ac7d0c8593235e7e5c101a4d4de31db7ad8f2a02daa90239f1ff9d4c6fe3e56047d672510557778b17923fbecd73ed42b49047f8701dc19f', '2025-10-05 22:25:37');

-- --------------------------------------------------------

--
-- Struktur dari tabel `produk`
--

CREATE TABLE `produk` (
  `id_produk` varchar(20) NOT NULL,
  `nama_produk` varchar(100) NOT NULL,
  `quantity` int(11) DEFAULT 0,
  `harga_supplier` decimal(12,2) NOT NULL,
  `harga_jual` decimal(12,2) DEFAULT NULL,
  `berat` decimal(10,2) DEFAULT 0.00,
  `kategori` varchar(20) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data untuk tabel `produk`
--

INSERT INTO `produk` (`id_produk`, `nama_produk`, `quantity`, `harga_supplier`, `harga_jual`, `berat`, `kategori`) VALUES
('1', 'Ayam Potong Dada', 27, 45000.00, 54000.00, 1.00, 'daging'),
('10', 'Ikan Dori', 29, 45000.00, 54000.00, 1.00, 'daging'),
('11', 'Ikan Salmon', 15, 180000.00, 216000.00, 1.00, 'daging'),
('12', 'Ikan Tuna', 30, 150000.00, 180000.00, 1.00, 'daging'),
('2', 'Ayam Potong Paha', 28, 40000.00, 48000.00, 1.00, 'daging'),
('3', 'Ayam Potong Sayap', 20, 75000.00, 90000.00, 1.00, 'daging'),
('4', 'Ayam Fillet', 14, 70000.00, 84000.00, 1.00, 'daging'),
('5', 'Sapi Giling', 17, 120000.00, 144000.00, 1.00, 'daging'),
('6', 'Sapi Slice', 29, 150000.00, 180000.00, 1.00, 'daging'),
('7', 'Sapi Buntut', 15, 90000.00, 108000.00, 1.00, 'daging'),
('8', 'Sapi Iga', 19, 110000.00, 132000.00, 1.00, 'daging'),
('9', 'Ikan Bandeng', 40, 35000.00, 42000.00, 1.00, 'daging'),
('SY001', 'Broccoli Organik Beku 1kg', 499, 26500.00, 31800.00, 1.00, 'sayur'),
('SY002', 'Bayam Organik Cacah 1kg', 491, 25500.00, 30600.00, 1.00, 'sayur'),
('SY003', 'Wortel Dadu Organik 1kg', 476, 32000.00, 38400.00, 1.00, 'sayur'),
('SY004', 'Buncis Organik Potong 1 kg', 499, 28000.00, 33600.00, 1.00, 'sayur'),
('SY005', 'Kacang Polong Organik 1 kg', 500, 38500.00, 46200.00, 1.00, 'sayur'),
('SY006', 'Edamame Organik 1kg', 500, 34500.00, 41400.00, 1.00, 'sayur'),
('SY007', 'Kembang Kol Beku 1kg', 470, 23000.00, 27600.00, 1.00, 'sayur'),
('SY008', 'Jagung Pipil Manis 1kg', 499, 27000.00, 32400.00, 1.00, 'sayur'),
('SY009', 'Mix Veggies Beku 1kg', 500, 32000.00, 38400.00, 1.00, 'sayur'),
('SY010', 'Okra Iris 1kg', 500, 25000.00, 30000.00, 1.00, 'sayur'),
('SY011', 'Asparagus Organik Beku 1 kg', 100, 28000.00, 33600.00, 1.00, 'sayur'),
('SY012', 'Bawang Putih Potong 1 kg', 458, 19000.00, 22800.00, 1.00, 'sayur'),
('SY013', 'Kentang Potong Dadu', 500, 35000.00, 42000.00, 1.00, 'sayur'),
('SY014', 'Seledri Beku 1 kg', 500, 23500.00, 28200.00, 1.00, 'sayur');

--
-- Trigger `produk`
--
DELIMITER $$
CREATE TRIGGER `set_harga_jual_otomatis` BEFORE INSERT ON `produk` FOR EACH ROW BEGIN
    SET NEW.harga_jual = NEW.harga_supplier * 1.2; 
END
$$
DELIMITER ;
DELIMITER $$
CREATE TRIGGER `update_harga_jual` BEFORE UPDATE ON `produk` FOR EACH ROW BEGIN
    SET NEW.harga_jual = NEW.harga_supplier * 1.2;
END
$$
DELIMITER ;
DELIMITER $$
CREATE TRIGGER `update_harga_jual_otomatis` BEFORE UPDATE ON `produk` FOR EACH ROW BEGIN
    IF NEW.harga_supplier <> OLD.harga_supplier THEN
        SET NEW.harga_jual = NEW.harga_supplier * 1.2;
    END IF;
END
$$
DELIMITER ;

-- --------------------------------------------------------

--
-- Struktur dari tabel `transaksi`
--

CREATE TABLE `transaksi` (
  `id_transaksi` int(11) NOT NULL,
  `tanggal` timestamp NOT NULL DEFAULT current_timestamp(),
  `customer_id` varchar(50) DEFAULT NULL,
  `total_harga` decimal(12,2) DEFAULT NULL,
  `metode_bayar` enum('cash','debit','qris') DEFAULT NULL,
  `kasir_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data untuk tabel `transaksi`
--

INSERT INTO `transaksi` (`id_transaksi`, `tanggal`, `customer_id`, `total_harga`, `metode_bayar`, `kasir_id`) VALUES
(1, '2025-10-04 18:53:26', '1', 110000.00, 'cash', 0),
(2, '2025-10-04 19:01:47', NULL, 185000.00, 'debit', 0),
(3, '2025-10-04 19:15:48', NULL, 280000.00, 'qris', 0),
(4, '2025-10-05 15:28:32', NULL, 93600.00, 'debit', 1),
(5, '2025-10-05 15:53:21', NULL, 79800.00, 'cash', 1);

-- --------------------------------------------------------

--
-- Struktur dari tabel `transaksi_detail`
--

CREATE TABLE `transaksi_detail` (
  `id_detail` int(11) NOT NULL,
  `id_transaksi` int(11) DEFAULT NULL,
  `id_produk` varchar(20) DEFAULT NULL,
  `jumlah` int(11) NOT NULL,
  `harga_satuan` decimal(12,2) DEFAULT NULL,
  `total_harga` decimal(12,2) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data untuk tabel `transaksi_detail`
--

INSERT INTO `transaksi_detail` (`id_detail`, `id_transaksi`, `id_produk`, `jumlah`, `harga_satuan`, `total_harga`) VALUES
(1, 1, '1', 2, 55000.00, 110000.00),
(2, 2, '4', 1, 80000.00, 80000.00),
(3, 2, '1', 1, 55000.00, 55000.00),
(4, 2, '2', 1, 50000.00, 50000.00),
(5, 3, '8', 1, 120000.00, 120000.00),
(6, 3, '6', 1, 160000.00, 160000.00),
(7, 4, 'SY002', 2, 30600.00, 61200.00),
(8, 4, 'SY008', 1, 32400.00, 32400.00),
(9, 5, 'SY001', 1, 31800.00, 31800.00),
(10, 5, '2', 1, 48000.00, 48000.00);

-- --------------------------------------------------------

--
-- Struktur dari tabel `transaksi_pasokan`
--

CREATE TABLE `transaksi_pasokan` (
  `id_resi` int(11) NOT NULL,
  `id_order` int(11) NOT NULL,
  `id_retail` int(11) NOT NULL,
  `id_supplier` int(11) NOT NULL,
  `nama_supplier` varchar(100) DEFAULT NULL,
  `nama_distributor` varchar(100) DEFAULT NULL,
  `status` enum('CREATED','ON_DELIVERY','DELIVERED','FAILED') DEFAULT 'CREATED',
  `tanggal` timestamp NOT NULL DEFAULT current_timestamp(),
  `total_pembayaran` decimal(12,2) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Struktur dari tabel `transaksi_pasokan_detail`
--

CREATE TABLE `transaksi_pasokan_detail` (
  `id_detail` int(11) NOT NULL,
  `id_resi` int(11) NOT NULL,
  `id_produk` varchar(20) DEFAULT NULL,
  `jumlah` int(11) DEFAULT 0,
  `harga_satuan` decimal(12,2) DEFAULT 0.00,
  `total_harga` decimal(12,2) DEFAULT 0.00
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Indexes for dumped tables
--

--
-- Indeks untuk tabel `admin_users`
--
ALTER TABLE `admin_users`
  ADD PRIMARY KEY (`admin_id`),
  ADD UNIQUE KEY `username` (`username`),
  ADD UNIQUE KEY `email` (`email`);

--
-- Indeks untuk tabel `kasir_users`
--
ALTER TABLE `kasir_users`
  ADD PRIMARY KEY (`kasir_id`),
  ADD UNIQUE KEY `username` (`username`),
  ADD UNIQUE KEY `email` (`email`);

--
-- Indeks untuk tabel `produk`
--
ALTER TABLE `produk`
  ADD PRIMARY KEY (`id_produk`);

--
-- Indeks untuk tabel `transaksi`
--
ALTER TABLE `transaksi`
  ADD PRIMARY KEY (`id_transaksi`);

--
-- Indeks untuk tabel `transaksi_detail`
--
ALTER TABLE `transaksi_detail`
  ADD PRIMARY KEY (`id_detail`),
  ADD KEY `fk_transaksi` (`id_transaksi`),
  ADD KEY `fk_produk` (`id_produk`);

--
-- Indeks untuk tabel `transaksi_pasokan`
--
ALTER TABLE `transaksi_pasokan`
  ADD PRIMARY KEY (`id_resi`);

--
-- Indeks untuk tabel `transaksi_pasokan_detail`
--
ALTER TABLE `transaksi_pasokan_detail`
  ADD PRIMARY KEY (`id_detail`),
  ADD KEY `fk_pasokan_produk` (`id_produk`),
  ADD KEY `fk_pasokan_resi` (`id_resi`);

--
-- AUTO_INCREMENT untuk tabel yang dibuang
--

--
-- AUTO_INCREMENT untuk tabel `admin_users`
--
ALTER TABLE `admin_users`
  MODIFY `admin_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT untuk tabel `kasir_users`
--
ALTER TABLE `kasir_users`
  MODIFY `kasir_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT untuk tabel `transaksi`
--
ALTER TABLE `transaksi`
  MODIFY `id_transaksi` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- AUTO_INCREMENT untuk tabel `transaksi_detail`
--
ALTER TABLE `transaksi_detail`
  MODIFY `id_detail` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=11;

--
-- AUTO_INCREMENT untuk tabel `transaksi_pasokan`
--
ALTER TABLE `transaksi_pasokan`
  MODIFY `id_resi` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;

--
-- AUTO_INCREMENT untuk tabel `transaksi_pasokan_detail`
--
ALTER TABLE `transaksi_pasokan_detail`
  MODIFY `id_detail` int(11) NOT NULL AUTO_INCREMENT;

--
-- Ketidakleluasaan untuk tabel pelimpahan (Dumped Tables)
--

--
-- Ketidakleluasaan untuk tabel `transaksi_detail`
--
ALTER TABLE `transaksi_detail`
  ADD CONSTRAINT `fk_produk` FOREIGN KEY (`id_produk`) REFERENCES `produk` (`id_produk`),
  ADD CONSTRAINT `fk_transaksi` FOREIGN KEY (`id_transaksi`) REFERENCES `transaksi` (`id_transaksi`);

--
-- Ketidakleluasaan untuk tabel `transaksi_pasokan_detail`
--
ALTER TABLE `transaksi_pasokan_detail`
  ADD CONSTRAINT `fk_pasokan_produk` FOREIGN KEY (`id_produk`) REFERENCES `produk` (`id_produk`) ON DELETE SET NULL ON UPDATE CASCADE,
  ADD CONSTRAINT `fk_pasokan_resi` FOREIGN KEY (`id_resi`) REFERENCES `transaksi_pasokan` (`id_resi`) ON UPDATE CASCADE;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
