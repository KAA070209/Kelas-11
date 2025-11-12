-- MariaDB dump 10.19  Distrib 10.4.32-MariaDB, for Win64 (AMD64)
--
-- Host: localhost    Database: tbl_database
-- ------------------------------------------------------
-- Server version	10.4.32-MariaDB

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `azka_biodata`
--

DROP TABLE IF EXISTS `azka_biodata`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `azka_biodata` (
  `NIS` varchar(8) NOT NULL,
  `nama_siswa` tinytext DEFAULT NULL,
  `alamat` varchar(255) DEFAULT NULL,
  `kelas` varchar(12) DEFAULT NULL,
  `jenis_kelamin` tinytext DEFAULT NULL,
  `usia` tinyint(4) DEFAULT NULL,
  `gol_darah` tinytext DEFAULT NULL,
  `tempat_lahir` tinytext DEFAULT NULL,
  `tgl_lahir` date DEFAULT NULL,
  `no_tlp` tinyint(4) DEFAULT NULL,
  PRIMARY KEY (`NIS`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `azka_biodata`
--

LOCK TABLES `azka_biodata` WRITE;
/*!40000 ALTER TABLE `azka_biodata` DISABLE KEYS */;
/*!40000 ALTER TABLE `azka_biodata` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `tbl_absen_siswa_azka`
--

DROP TABLE IF EXISTS `tbl_absen_siswa_azka`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `tbl_absen_siswa_azka` (
  `no_absen` varchar(10) NOT NULL,
  `NIS` varchar(20) DEFAULT NULL,
  `nama` tinytext DEFAULT NULL,
  `kehadiran` varchar(30) DEFAULT NULL,
  `tanggal` date DEFAULT NULL,
  PRIMARY KEY (`no_absen`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `tbl_absen_siswa_azka`
--

LOCK TABLES `tbl_absen_siswa_azka` WRITE;
/*!40000 ALTER TABLE `tbl_absen_siswa_azka` DISABLE KEYS */;
/*!40000 ALTER TABLE `tbl_absen_siswa_azka` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `tbl_guru_azka`
--

DROP TABLE IF EXISTS `tbl_guru_azka`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `tbl_guru_azka` (
  `id_guru` varchar(255) NOT NULL,
  `nama_guru` varchar(50) DEFAULT NULL,
  `alamat` varchar(255) DEFAULT NULL,
  `tempat_lahir` tinytext DEFAULT NULL,
  `tgl_lahir` date DEFAULT NULL,
  `no_tlp` tinyint(4) DEFAULT NULL,
  `jenis_kelamin` tinytext DEFAULT NULL,
  `agama` tinytext DEFAULT NULL,
  `email` varchar(255) DEFAULT NULL,
  `tanggal_join` date DEFAULT NULL,
  PRIMARY KEY (`id_guru`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `tbl_guru_azka`
--

LOCK TABLES `tbl_guru_azka` WRITE;
/*!40000 ALTER TABLE `tbl_guru_azka` DISABLE KEYS */;
/*!40000 ALTER TABLE `tbl_guru_azka` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `tbl_jadwal_pelajaran_azka`
--

DROP TABLE IF EXISTS `tbl_jadwal_pelajaran_azka`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `tbl_jadwal_pelajaran_azka` (
  `Senin` varchar(100) NOT NULL,
  `Selasa` varchar(255) DEFAULT NULL,
  `Rabu` varchar(255) DEFAULT NULL,
  `Kamis` varchar(255) DEFAULT NULL,
  `Jumat` varchar(255) DEFAULT NULL,
  PRIMARY KEY (`Senin`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `tbl_jadwal_pelajaran_azka`
--

LOCK TABLES `tbl_jadwal_pelajaran_azka` WRITE;
/*!40000 ALTER TABLE `tbl_jadwal_pelajaran_azka` DISABLE KEYS */;
/*!40000 ALTER TABLE `tbl_jadwal_pelajaran_azka` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `tbl_mapel_azka`
--

DROP TABLE IF EXISTS `tbl_mapel_azka`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `tbl_mapel_azka` (
  `kode_mapel` varchar(5) NOT NULL,
  `nama_mapel` tinytext DEFAULT NULL,
  `tingkat` varchar(20) DEFAULT NULL,
  `kurikulum` varchar(50) DEFAULT NULL,
  `keterangan` varchar(255) DEFAULT NULL,
  PRIMARY KEY (`kode_mapel`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `tbl_mapel_azka`
--

LOCK TABLES `tbl_mapel_azka` WRITE;
/*!40000 ALTER TABLE `tbl_mapel_azka` DISABLE KEYS */;
/*!40000 ALTER TABLE `tbl_mapel_azka` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `tbl_nilai_azka`
--

DROP TABLE IF EXISTS `tbl_nilai_azka`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `tbl_nilai_azka` (
  `id_nilai` int(11) NOT NULL,
  `NIS` char(10) DEFAULT NULL,
  `nama_mapel` char(10) DEFAULT NULL,
  `nilai_uh1` int(11) DEFAULT NULL,
  `nilai_uh2` int(11) DEFAULT NULL,
  `nilai_uts` int(11) DEFAULT NULL,
  `nilai_uas` int(11) DEFAULT NULL,
  PRIMARY KEY (`id_nilai`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `tbl_nilai_azka`
--

LOCK TABLES `tbl_nilai_azka` WRITE;
/*!40000 ALTER TABLE `tbl_nilai_azka` DISABLE KEYS */;
/*!40000 ALTER TABLE `tbl_nilai_azka` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2025-08-07 14:53:46
