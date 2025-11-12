-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Nov 06, 2025 at 04:36 AM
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
-- Database: `db_sekolah_mazkasn`
--

-- --------------------------------------------------------

--
-- Table structure for table `tbl_mapel_azka`
--

CREATE TABLE `tbl_mapel_azka` (
  `id_mapel` int(11) NOT NULL,
  `nama_mapel` varchar(100) NOT NULL,
  `jumlah_jam` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tbl_mapel_azka`
--

INSERT INTO `tbl_mapel_azka` (`id_mapel`, `nama_mapel`, `jumlah_jam`) VALUES
(1, 'Matematika', 3),
(2, 'Bahasa Indonesia', 2),
(3, 'Bahasa Jepang', 2);

-- --------------------------------------------------------

--
-- Table structure for table `tbl_nilai_azka`
--

CREATE TABLE `tbl_nilai_azka` (
  `id_nilai` int(11) NOT NULL,
  `NIS` varchar(50) NOT NULL,
  `id_mapel` int(11) NOT NULL,
  `nilai_harian` float NOT NULL,
  `nilai_uts` float NOT NULL,
  `nilai_uas` float NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tbl_nilai_azka`
--

INSERT INTO `tbl_nilai_azka` (`id_nilai`, `NIS`, `id_mapel`, `nilai_harian`, `nilai_uts`, `nilai_uas`) VALUES
(1, '10243285 ', 1, 80, 85, 95),
(2, '10243286 ', 2, 80, 90, 75),
(3, '10243287', 2, 85, 90, 90),
(4, '10243285 ', 3, 95, 90, 85);

-- --------------------------------------------------------

--
-- Table structure for table `tbl_siswa_azka`
--

CREATE TABLE `tbl_siswa_azka` (
  `NIS` varchar(50) NOT NULL,
  `nama` varchar(50) NOT NULL,
  `alamat` varchar(255) NOT NULL,
  `Jenis_Kelamin` varchar(50) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tbl_siswa_azka`
--

INSERT INTO `tbl_siswa_azka` (`NIS`, `nama`, `alamat`, `Jenis_Kelamin`) VALUES
('10243285 ', 'Ahkam Ihsanul Mizan', 'Ngamprah', 'Laki-laki'),
('10243286 ', 'Alfin Bathosan', 'Sangkuriang', 'Laki-laki'),
('10243287', 'Anisa Jaya Lestari', 'Kamarung', 'Perempuan'),
('10243288', 'Dean Petra Betti', 'Tegal Kawung', 'Laki-laki'),
('10243289', 'Elva', 'Kp. Nyalindung', 'Perempuan'),
('10243290', 'Excel Rinda Dwiki Darmawan', 'Kolonel Masturi', 'Laki-laki'),
('10243291', 'Fadlan', 'Citereup', 'Laki-laki'),
('10243292', 'Fahri Hadi ', 'Jl Padasuka', 'Laki-laki'),
('10243293', 'Fauzan Aby ', 'Pojok ', 'Laki-laki'),
('10243294', 'Fauzi Irwana', 'Pasar Kuda', 'Laki-laki'),
('10243295', 'Hail Sukma', 'Haji Gofur\r\n', 'Laki-Laki'),
('10243296', 'Istifa Falasifah', 'Citereup', 'Perempuan'),
('10243297', 'Dirgahayu', 'Citereup', 'Laki-laki'),
('10243298', 'Muhammad Ramdan', 'Citereup\r\n\r\n', 'Laki-Laki'),
('10243299', 'Rizki Ardiansyah', 'Paku Haji', 'Laki-laki'),
('10243300', 'Muhammad Akbar ', 'Jl. Padasuka\r\n\r\n', 'Laki-Laki'),
('10243301', 'Muhammad Alif Firdaus', 'Jl. Kebon Kopi\r\n\r\n', 'Laki-Laki'),
('10243302', 'Muhammad Azzam', 'Jl. Ciawi Tali\r\n', 'Laki-Laki'),
('10243303', 'Muhammad Azka Sa\'adi Nabhan', 'Jl Pangauban,Perumahan Pangauban Silih Asih Blok M58, Kec.Batujajar\r\n', 'Laki-Laki'),
('10243304', 'Muhammad Chandra Pratama', 'Buciper', 'Laki-laki'),
('10243305', 'Muhammad Ezra Taufani', 'Pondok Cibaligo \r\n\r\n', 'Laki-Laki'),
('10243307', 'Novi Ropiah', 'Cibabat', 'Perempuan'),
('10243308', 'Novri Krisna', 'Sangkuriang', 'Laki-laki'),
('10243309', 'Raditya R', 'Padalarang', 'Laki-laki'),
('10243310 ', 'Rafasya A', 'Padalarang', 'Laki-laki'),
('10243311', 'Rahma Khairul Hawa', 'Cibabat Cigugur ', 'Perempuan'),
('10243312', 'Raihan Fadlansyah', 'Kamarung', 'Laki-laki'),
('10243313', 'Rayhan Rizky ', 'Ciawi Tali', 'Laki-laki'),
('10243314', 'Revita Gadis Amijaya', 'Padaasih', 'Perempuan'),
('10243315', 'Rizki Ahmad M', 'Citereup', 'Laki-laki'),
('10243316', 'Rizqy Ramadhan Indrawan Putra', 'Pancanaka', 'Laki-laki'),
('10243319', 'Yoga Pratama ', 'Citereup', 'Laki-laki'),
('10243320', 'Yunifa Rizky', 'Sangkuriang', 'Perempuan');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `tbl_mapel_azka`
--
ALTER TABLE `tbl_mapel_azka`
  ADD PRIMARY KEY (`id_mapel`);

--
-- Indexes for table `tbl_nilai_azka`
--
ALTER TABLE `tbl_nilai_azka`
  ADD PRIMARY KEY (`id_nilai`),
  ADD KEY `NIS` (`NIS`),
  ADD KEY `id_mapel` (`id_mapel`);

--
-- Indexes for table `tbl_siswa_azka`
--
ALTER TABLE `tbl_siswa_azka`
  ADD PRIMARY KEY (`NIS`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `tbl_mapel_azka`
--
ALTER TABLE `tbl_mapel_azka`
  MODIFY `id_mapel` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- AUTO_INCREMENT for table `tbl_nilai_azka`
--
ALTER TABLE `tbl_nilai_azka`
  MODIFY `id_nilai` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `tbl_nilai_azka`
--
ALTER TABLE `tbl_nilai_azka`
  ADD CONSTRAINT `tbl_nilai_azka_ibfk_1` FOREIGN KEY (`NIS`) REFERENCES `tbl_siswa_azka` (`NIS`),
  ADD CONSTRAINT `tbl_nilai_azka_ibfk_2` FOREIGN KEY (`id_mapel`) REFERENCES `tbl_mapel_azka` (`id_mapel`) ON DELETE CASCADE;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
