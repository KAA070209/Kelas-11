-- MariaDB dump 10.19  Distrib 10.4.32-MariaDB, for Win64 (AMD64)
--
-- Host: localhost    Database: db_sekolah_azka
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
-- Table structure for table `tbl_barang_azka`
--

DROP TABLE IF EXISTS `tbl_barang_azka`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `tbl_barang_azka` (
  `kode_barang` char(5) NOT NULL,
  `nama_barang` varchar(50) NOT NULL,
  `harga_satuan` int(11) NOT NULL,
  PRIMARY KEY (`kode_barang`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `tbl_barang_azka`
--

LOCK TABLES `tbl_barang_azka` WRITE;
/*!40000 ALTER TABLE `tbl_barang_azka` DISABLE KEYS */;
INSERT INTO `tbl_barang_azka` VALUES ('CR005','CDRW Asus',350000),('MN015','Monitor 15”',700000),('PR001','Printer HP',450000),('SC002','Scanner UX',400000);
/*!40000 ALTER TABLE `tbl_barang_azka` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `tbl_detail_transaksi_azka`
--

DROP TABLE IF EXISTS `tbl_detail_transaksi_azka`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `tbl_detail_transaksi_azka` (
  `nota` char(5) NOT NULL,
  `kode_barang` char(5) NOT NULL,
  `jumlah` int(11) DEFAULT NULL,
  `total_harga` int(11) DEFAULT NULL,
  PRIMARY KEY (`nota`,`kode_barang`),
  KEY `kode_barang` (`kode_barang`),
  CONSTRAINT `tbl_detail_transaksi_azka_ibfk_1` FOREIGN KEY (`nota`) REFERENCES `tbl_transaksi_azka` (`nota`),
  CONSTRAINT `tbl_detail_transaksi_azka_ibfk_2` FOREIGN KEY (`kode_barang`) REFERENCES `tbl_barang_azka` (`kode_barang`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `tbl_detail_transaksi_azka`
--

LOCK TABLES `tbl_detail_transaksi_azka` WRITE;
/*!40000 ALTER TABLE `tbl_detail_transaksi_azka` DISABLE KEYS */;
INSERT INTO `tbl_detail_transaksi_azka` VALUES ('NC001','PR001',1,450000),('NC001','SC002',1,400000),('NC002','CR005',1,350000),('NC002','MN015',1,700000);
/*!40000 ALTER TABLE `tbl_detail_transaksi_azka` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `tbl_pelanggan_azka`
--

DROP TABLE IF EXISTS `tbl_pelanggan_azka`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `tbl_pelanggan_azka` (
  `Kode_Pelanggan` char(4) NOT NULL,
  `nama_pelanggan` varchar(50) NOT NULL,
  `alamat` varchar(50) NOT NULL,
  PRIMARY KEY (`Kode_Pelanggan`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `tbl_pelanggan_azka`
--

LOCK TABLES `tbl_pelanggan_azka` WRITE;
/*!40000 ALTER TABLE `tbl_pelanggan_azka` DISABLE KEYS */;
INSERT INTO `tbl_pelanggan_azka` VALUES ('P001','Heru','Jl Jendral Sudirman'),('P002','Arif','Jl Jendral Sudirman');
/*!40000 ALTER TABLE `tbl_pelanggan_azka` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `tbl_transaksi_azka`
--

DROP TABLE IF EXISTS `tbl_transaksi_azka`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `tbl_transaksi_azka` (
  `nota` char(5) NOT NULL,
  `tanggal_pembelian` date NOT NULL,
  `kode_pelanggan` char(4) NOT NULL,
  `total_bayar` int(11) NOT NULL,
  PRIMARY KEY (`nota`),
  KEY `kode_pelanggan` (`kode_pelanggan`),
  CONSTRAINT `tbl_transaksi_azka_ibfk_1` FOREIGN KEY (`kode_pelanggan`) REFERENCES `tbl_pelanggan_azka` (`Kode_Pelanggan`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `tbl_transaksi_azka`
--

LOCK TABLES `tbl_transaksi_azka` WRITE;
/*!40000 ALTER TABLE `tbl_transaksi_azka` DISABLE KEYS */;
INSERT INTO `tbl_transaksi_azka` VALUES ('NC001','2004-03-03','P001',850000),('NC002','2004-03-05','P002',1050000);
/*!40000 ALTER TABLE `tbl_transaksi_azka` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2025-10-22 15:28:39
