-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Nov 06, 2025 at 08:42 AM
-- Server version: 10.4.32-MariaDB
-- PHP Version: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `db_m.azka.sn_xirplb`
--

-- --------------------------------------------------------

--
-- Table structure for table `tbl_barang_azka`
--

CREATE TABLE `tbl_barang_azka` (
  `kode_barang` varchar(255) NOT NULL,
  `nama_barang` varchar(100) NOT NULL,
  `id_kategori` int(11) NOT NULL,
  `merk` varchar(255) NOT NULL,
  `harga_beli` int(11) NOT NULL,
  `harga_jual` int(11) NOT NULL,
  `stok` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tbl_barang_azka`
--

INSERT INTO `tbl_barang_azka` (`kode_barang`, `nama_barang`, `id_kategori`, `merk`, `harga_beli`, `harga_jual`, `stok`) VALUES
('BG001', 'Mie goreng', 1, 'Indomie', 10000, 10000, 2),
('BG002', 'Baju', 3, 'Cardinal\r\n', 15000, 15000, 2),
('BG003', 'Sepatu', 2, 'Adidas', 350000, 350000, 2);

-- --------------------------------------------------------

--
-- Table structure for table `tbl_detail_transaksi_azka`
--

CREATE TABLE `tbl_detail_transaksi_azka` (
  `id_transaksi` varchar(255) NOT NULL,
  `kode_barang` varchar(255) NOT NULL,
  `qty` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tbl_detail_transaksi_azka`
--

INSERT INTO `tbl_detail_transaksi_azka` (`id_transaksi`, `kode_barang`, `qty`) VALUES
('TR001', 'BG001', 2),
('TR002', 'BG001', 2);

-- --------------------------------------------------------

--
-- Table structure for table `tbl_head_transaksi_azka`
--

CREATE TABLE `tbl_head_transaksi_azka` (
  `id_transaksi` varchar(100) NOT NULL,
  `tanggal` date NOT NULL,
  `kode_pelanggan` varchar(255) NOT NULL,
  `kode_petugas` varchar(100) NOT NULL,
  `diskon` int(11) NOT NULL,
  `total_belanja` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tbl_head_transaksi_azka`
--

INSERT INTO `tbl_head_transaksi_azka` (`id_transaksi`, `tanggal`, `kode_pelanggan`, `kode_petugas`, `diskon`, `total_belanja`) VALUES
('TR001', '2025-11-06', 'PG001', 'PT001', 100000, 350000),
('TR002', '2025-11-06', 'PG002', 'PT001', 10000, 50000);

-- --------------------------------------------------------

--
-- Table structure for table `tbl_kategori_azka`
--

CREATE TABLE `tbl_kategori_azka` (
  `id_kategori` int(11) NOT NULL,
  `nama_kategori` varchar(100) NOT NULL,
  `keterangan` varchar(255) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tbl_kategori_azka`
--

INSERT INTO `tbl_kategori_azka` (`id_kategori`, `nama_kategori`, `keterangan`) VALUES
(1, 'Mie', '-'),
(2, 'Sepatu', '-'),
(3, 'Baju', '-');

-- --------------------------------------------------------

--
-- Table structure for table `tbl_pelanggan_azka`
--

CREATE TABLE `tbl_pelanggan_azka` (
  `kode_pelanggan` varchar(50) NOT NULL,
  `nama_pelanggan` varchar(100) NOT NULL,
  `alamat` varchar(255) NOT NULL,
  `no_tlp` varchar(255) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tbl_pelanggan_azka`
--

INSERT INTO `tbl_pelanggan_azka` (`kode_pelanggan`, `nama_pelanggan`, `alamat`, `no_tlp`) VALUES
('PG001', 'Azka', 'btjar', '123456'),
('PG002', 'Alif', 'Cibereum', '1354253264'),
('PG003', 'Azzam', 'Citreup', '1343452366');

-- --------------------------------------------------------

--
-- Table structure for table `tbl_petugas_azka`
--

CREATE TABLE `tbl_petugas_azka` (
  `kode_petugas` varchar(100) NOT NULL,
  `nama_petugas` varchar(100) NOT NULL,
  `id_role` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tbl_petugas_azka`
--

INSERT INTO `tbl_petugas_azka` (`kode_petugas`, `nama_petugas`, `id_role`) VALUES
('PT001', 'Chandra', 1),
('PT002', 'Hail', 2),
('PT003', 'Novri', 3);

-- --------------------------------------------------------

--
-- Table structure for table `tbl_role_azka`
--

CREATE TABLE `tbl_role_azka` (
  `id_role` int(11) NOT NULL,
  `nama_role` varchar(255) NOT NULL,
  `keterangan` varchar(255) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tbl_role_azka`
--

INSERT INTO `tbl_role_azka` (`id_role`, `nama_role`, `keterangan`) VALUES
(1, 'petugas', ' -'),
(2, 'petugas', '-'),
(3, 'petugas', '-\r\n');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `tbl_barang_azka`
--
ALTER TABLE `tbl_barang_azka`
  ADD PRIMARY KEY (`kode_barang`),
  ADD KEY `id_kategori` (`id_kategori`),
  ADD KEY `kode_barang` (`kode_barang`);

--
-- Indexes for table `tbl_detail_transaksi_azka`
--
ALTER TABLE `tbl_detail_transaksi_azka`
  ADD KEY `kode_barang` (`kode_barang`),
  ADD KEY `id_transaksi` (`id_transaksi`);

--
-- Indexes for table `tbl_head_transaksi_azka`
--
ALTER TABLE `tbl_head_transaksi_azka`
  ADD PRIMARY KEY (`id_transaksi`),
  ADD KEY `kode_pelanggan` (`kode_pelanggan`),
  ADD KEY `kode_petugas` (`kode_petugas`);

--
-- Indexes for table `tbl_kategori_azka`
--
ALTER TABLE `tbl_kategori_azka`
  ADD PRIMARY KEY (`id_kategori`);

--
-- Indexes for table `tbl_pelanggan_azka`
--
ALTER TABLE `tbl_pelanggan_azka`
  ADD PRIMARY KEY (`kode_pelanggan`);

--
-- Indexes for table `tbl_petugas_azka`
--
ALTER TABLE `tbl_petugas_azka`
  ADD PRIMARY KEY (`kode_petugas`),
  ADD KEY `id_role` (`id_role`);

--
-- Indexes for table `tbl_role_azka`
--
ALTER TABLE `tbl_role_azka`
  ADD PRIMARY KEY (`id_role`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `tbl_kategori_azka`
--
ALTER TABLE `tbl_kategori_azka`
  MODIFY `id_kategori` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `tbl_barang_azka`
--
ALTER TABLE `tbl_barang_azka`
  ADD CONSTRAINT `tbl_barang_azka_ibfk_1` FOREIGN KEY (`id_kategori`) REFERENCES `tbl_kategori_azka` (`id_kategori`);

--
-- Constraints for table `tbl_detail_transaksi_azka`
--
ALTER TABLE `tbl_detail_transaksi_azka`
  ADD CONSTRAINT `tbl_detail_transaksi_azka_ibfk_1` FOREIGN KEY (`kode_barang`) REFERENCES `tbl_barang_azka` (`kode_barang`),
  ADD CONSTRAINT `tbl_detail_transaksi_azka_ibfk_2` FOREIGN KEY (`id_transaksi`) REFERENCES `tbl_head_transaksi_azka` (`id_transaksi`);

--
-- Constraints for table `tbl_head_transaksi_azka`
--
ALTER TABLE `tbl_head_transaksi_azka`
  ADD CONSTRAINT `fk_pelanggan` FOREIGN KEY (`kode_pelanggan`) REFERENCES `tbl_pelanggan_azka` (`kode_pelanggan`),
  ADD CONSTRAINT `fk_petugas` FOREIGN KEY (`kode_petugas`) REFERENCES `tbl_petugas_azka` (`kode_petugas`);

--
-- Constraints for table `tbl_petugas_azka`
--
ALTER TABLE `tbl_petugas_azka`
  ADD CONSTRAINT `tbl_petugas_azka_ibfk_1` FOREIGN KEY (`id_role`) REFERENCES `tbl_role_azka` (`id_role`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
