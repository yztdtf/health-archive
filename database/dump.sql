-- MySQL dump 10.13  Distrib 9.6.0, for macos26.2 (arm64)
--
-- Host: localhost    Database: health_archive
-- ------------------------------------------------------
-- Server version	9.6.0

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8mb4 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `checkup_categories`
--

DROP TABLE IF EXISTS `checkup_categories`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `checkup_categories` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL,
  `sort_order` int DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `ix_checkup_categories_id` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=10 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `checkup_categories`
--

LOCK TABLES `checkup_categories` WRITE;
/*!40000 ALTER TABLE `checkup_categories` DISABLE KEYS */;
INSERT INTO `checkup_categories` VALUES (1,'一般检查',1),(2,'血常规',2),(3,'尿常规',3),(4,'肝功能',4),(5,'血脂',5),(6,'肾功能',6),(7,'血糖',7),(8,'肿瘤标志物',8),(9,'甲状腺功能',9);
/*!40000 ALTER TABLE `checkup_categories` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `checkup_items`
--

DROP TABLE IF EXISTS `checkup_items`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `checkup_items` (
  `id` int NOT NULL AUTO_INCREMENT,
  `category_id` int NOT NULL,
  `name` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `unit` varchar(20) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `reference_low` float DEFAULT NULL,
  `reference_high` float DEFAULT NULL,
  `description` text COLLATE utf8mb4_unicode_ci,
  `item_type` enum('quantitative','qualitative') COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `category_id` (`category_id`),
  KEY `ix_checkup_items_id` (`id`),
  CONSTRAINT `checkup_items_ibfk_1` FOREIGN KEY (`category_id`) REFERENCES `checkup_categories` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=35 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `checkup_items`
--

LOCK TABLES `checkup_items` WRITE;
/*!40000 ALTER TABLE `checkup_items` DISABLE KEYS */;
INSERT INTO `checkup_items` VALUES (1,1,'身高','cm',150,190,NULL,'quantitative'),(2,1,'体重','kg',45,85,NULL,'quantitative'),(3,1,'体重指数(BMI)','kg/m²',18.5,24.9,NULL,'quantitative'),(4,1,'收缩压','mmHg',90,140,NULL,'quantitative'),(5,1,'舒张压','mmHg',60,90,NULL,'quantitative'),(6,1,'脉搏','次/分',60,100,NULL,'quantitative'),(7,2,'白细胞计数','10⁹/L',3.5,9.5,NULL,'quantitative'),(8,2,'红细胞计数','10¹²/L',3.8,5.8,NULL,'quantitative'),(9,2,'血红蛋白','g/L',115,175,NULL,'quantitative'),(10,2,'血小板计数','10⁹/L',125,350,NULL,'quantitative'),(11,3,'尿蛋白','',NULL,NULL,NULL,'qualitative'),(12,3,'尿糖','',NULL,NULL,NULL,'qualitative'),(13,3,'尿隐血','',NULL,NULL,NULL,'qualitative'),(14,4,'丙氨酸氨基转氨酶(ALT)','U/L',0,40,NULL,'quantitative'),(15,4,'谷草转氨酶(AST)','U/L',0,40,NULL,'quantitative'),(16,4,'总胆红素(TBil)','μmol/L',0,26,NULL,'quantitative'),(17,4,'谷氨酰转肽酶(GGT)','U/L',0,60,NULL,'quantitative'),(18,4,'碱性磷酸酶(ALP)','U/L',45,125,NULL,'quantitative'),(19,5,'总胆固醇(TC)','mmol/L',0,5.18,NULL,'quantitative'),(20,5,'甘油三酯(TG)','mmol/L',0,1.7,NULL,'quantitative'),(21,5,'高密度脂蛋白(HDL)','mmol/L',1.04,1.55,NULL,'quantitative'),(22,5,'低密度脂蛋白(LDL)','mmol/L',0,3.37,NULL,'quantitative'),(23,6,'尿素氮','mmol/L',2.6,7.5,NULL,'quantitative'),(24,6,'肌酐','μmol/L',57,111,NULL,'quantitative'),(25,6,'尿酸(UA)','μmol/L',155,428,NULL,'quantitative'),(26,7,'空腹血糖','mmol/L',3.9,6.1,NULL,'quantitative'),(27,8,'甲胎蛋白(AFP)','ng/mL',0,7,NULL,'quantitative'),(28,8,'癌胚抗原(CEA)','ng/mL',0,5,NULL,'quantitative'),(29,8,'糖类抗原CA-199','U/mL',0,27,NULL,'quantitative'),(30,8,'糖类抗原CA-125','U/mL',0,35,NULL,'quantitative'),(31,8,'糖类抗原CA-153','U/mL',0,31.3,NULL,'quantitative'),(32,9,'T3','nmol/L',1.3,3.1,NULL,'quantitative'),(33,9,'T4','nmol/L',66,181,NULL,'quantitative'),(34,9,'TSH','μIU/mL',0.27,4.2,NULL,'quantitative');
/*!40000 ALTER TABLE `checkup_items` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `checkup_reports`
--

DROP TABLE IF EXISTS `checkup_reports`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `checkup_reports` (
  `id` int NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `institution_id` int DEFAULT NULL,
  `checkup_date` date NOT NULL,
  `package_name` varchar(50) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `notes` text COLLATE utf8mb4_unicode_ci,
  `created_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `user_id` (`user_id`),
  KEY `institution_id` (`institution_id`),
  KEY `ix_checkup_reports_id` (`id`),
  CONSTRAINT `checkup_reports_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE,
  CONSTRAINT `checkup_reports_ibfk_2` FOREIGN KEY (`institution_id`) REFERENCES `institutions` (`id`) ON DELETE SET NULL
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `checkup_reports`
--

LOCK TABLES `checkup_reports` WRITE;
/*!40000 ALTER TABLE `checkup_reports` DISABLE KEYS */;
INSERT INTO `checkup_reports` VALUES (1,2,1,'2023-03-15','A套餐-综合套餐','2023年度体检','2026-04-13 03:03:06'),(2,2,6,'2023-09-20','A套餐-综合套餐','2023年秋季体检（换了公立医院）','2026-04-13 03:03:06'),(3,2,4,'2024-04-10','A套餐-综合套餐','2024年度体检','2026-04-13 03:03:06'),(4,2,2,'2024-10-08','B套餐-心脑血管','2024年秋季体检（心脑血管专项）','2026-04-13 03:03:06'),(5,2,5,'2025-03-25','A套餐-综合套餐','2025年度体检（控制饮食后改善）','2026-04-13 03:03:06');
/*!40000 ALTER TABLE `checkup_reports` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `checkup_results`
--

DROP TABLE IF EXISTS `checkup_results`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `checkup_results` (
  `id` int NOT NULL AUTO_INCREMENT,
  `report_id` int NOT NULL,
  `item_id` int NOT NULL,
  `value_numeric` float DEFAULT NULL,
  `value_text` varchar(255) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `is_abnormal` tinyint(1) DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `report_id` (`report_id`),
  KEY `item_id` (`item_id`),
  KEY `ix_checkup_results_id` (`id`),
  CONSTRAINT `checkup_results_ibfk_1` FOREIGN KEY (`report_id`) REFERENCES `checkup_reports` (`id`) ON DELETE CASCADE,
  CONSTRAINT `checkup_results_ibfk_2` FOREIGN KEY (`item_id`) REFERENCES `checkup_items` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=131 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `checkup_results`
--

LOCK TABLES `checkup_results` WRITE;
/*!40000 ALTER TABLE `checkup_results` DISABLE KEYS */;
INSERT INTO `checkup_results` VALUES (1,1,1,175,NULL,0),(2,1,2,72,NULL,0),(3,1,3,23.5,NULL,0),(4,1,4,125,NULL,0),(5,1,5,80,NULL,0),(6,1,6,72,NULL,0),(7,1,7,6.2,NULL,0),(8,1,8,4.8,NULL,0),(9,1,9,148,NULL,0),(10,1,10,220,NULL,0),(11,1,14,28,NULL,0),(12,1,15,22,NULL,0),(13,1,16,12.5,NULL,0),(14,1,19,4.8,NULL,0),(15,1,20,1.2,NULL,0),(16,1,21,1.35,NULL,0),(17,1,22,2.8,NULL,0),(18,1,23,5.2,NULL,0),(19,1,24,78,NULL,0),(20,1,25,360,NULL,0),(21,1,26,5.1,NULL,0),(22,1,27,2.5,NULL,0),(23,1,28,1.8,NULL,0),(24,1,32,1.8,NULL,0),(25,1,33,98,NULL,0),(26,1,34,2.1,NULL,0),(27,2,1,175,NULL,0),(28,2,2,75,NULL,0),(29,2,3,24.5,NULL,0),(30,2,4,130,NULL,0),(31,2,5,82,NULL,0),(32,2,6,75,NULL,0),(33,2,7,6.8,NULL,0),(34,2,8,4.6,NULL,0),(35,2,9,145,NULL,0),(36,2,10,215,NULL,0),(37,2,14,35,NULL,0),(38,2,15,28,NULL,0),(39,2,16,14.2,NULL,0),(40,2,19,5.3,NULL,1),(41,2,20,1.5,NULL,0),(42,2,21,1.25,NULL,0),(43,2,22,3.2,NULL,0),(44,2,23,5.8,NULL,0),(45,2,24,82,NULL,0),(46,2,25,390,NULL,0),(47,2,26,5.6,NULL,0),(48,2,27,2.8,NULL,0),(49,2,28,2.1,NULL,0),(50,2,32,1.9,NULL,0),(51,2,33,102,NULL,0),(52,2,34,2.3,NULL,0),(53,3,1,175,NULL,0),(54,3,2,78,NULL,0),(55,3,3,25.5,NULL,1),(56,3,4,135,NULL,0),(57,3,5,85,NULL,0),(58,3,6,78,NULL,0),(59,3,7,7.5,NULL,0),(60,3,8,4.5,NULL,0),(61,3,9,142,NULL,0),(62,3,10,205,NULL,0),(63,3,14,42,NULL,1),(64,3,15,35,NULL,0),(65,3,16,15.8,NULL,0),(66,3,19,5.6,NULL,1),(67,3,20,1.9,NULL,1),(68,3,21,1.1,NULL,0),(69,3,22,3.5,NULL,1),(70,3,23,6.2,NULL,0),(71,3,24,88,NULL,0),(72,3,25,420,NULL,0),(73,3,26,6.3,NULL,1),(74,3,27,3,NULL,0),(75,3,28,2.5,NULL,0),(76,3,32,2,NULL,0),(77,3,33,108,NULL,0),(78,3,34,2.5,NULL,0),(79,4,1,175,NULL,0),(80,4,2,80,NULL,0),(81,4,3,26.1,NULL,1),(82,4,4,142,NULL,1),(83,4,5,92,NULL,1),(84,4,6,82,NULL,0),(85,4,7,8.2,NULL,0),(86,4,8,4.4,NULL,0),(87,4,9,140,NULL,0),(88,4,10,198,NULL,0),(89,4,14,48,NULL,1),(90,4,15,38,NULL,0),(91,4,16,18.2,NULL,0),(92,4,19,5.9,NULL,1),(93,4,20,2.2,NULL,1),(94,4,21,0.98,NULL,1),(95,4,22,3.8,NULL,1),(96,4,23,6.8,NULL,0),(97,4,24,92,NULL,0),(98,4,25,445,NULL,1),(99,4,26,6.8,NULL,1),(100,4,27,3.2,NULL,0),(101,4,28,2.8,NULL,0),(102,4,32,2.2,NULL,0),(103,4,33,115,NULL,0),(104,4,34,2.8,NULL,0),(105,5,1,175,NULL,0),(106,5,2,76,NULL,0),(107,5,3,24.8,NULL,0),(108,5,4,132,NULL,0),(109,5,5,84,NULL,0),(110,5,6,74,NULL,0),(111,5,7,6.5,NULL,0),(112,5,8,4.7,NULL,0),(113,5,9,146,NULL,0),(114,5,10,210,NULL,0),(115,5,14,32,NULL,0),(116,5,15,25,NULL,0),(117,5,16,13.5,NULL,0),(118,5,19,5,NULL,0),(119,5,20,1.4,NULL,0),(120,5,21,1.3,NULL,0),(121,5,22,3,NULL,0),(122,5,23,5.5,NULL,0),(123,5,24,80,NULL,0),(124,5,25,380,NULL,0),(125,5,26,5.5,NULL,0),(126,5,27,2.6,NULL,0),(127,5,28,1.9,NULL,0),(128,5,32,1.9,NULL,0),(129,5,33,100,NULL,0),(130,5,34,2.2,NULL,0);
/*!40000 ALTER TABLE `checkup_results` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `family_relations`
--

DROP TABLE IF EXISTS `family_relations`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `family_relations` (
  `id` int NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `relative_id` int NOT NULL,
  `relation_type` varchar(20) COLLATE utf8mb4_unicode_ci NOT NULL,
  `status` enum('pending','accepted','rejected') COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `created_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `user_id` (`user_id`),
  KEY `relative_id` (`relative_id`),
  KEY `ix_family_relations_id` (`id`),
  CONSTRAINT `family_relations_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE,
  CONSTRAINT `family_relations_ibfk_2` FOREIGN KEY (`relative_id`) REFERENCES `users` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `family_relations`
--

LOCK TABLES `family_relations` WRITE;
/*!40000 ALTER TABLE `family_relations` DISABLE KEYS */;
/*!40000 ALTER TABLE `family_relations` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `institutions`
--

DROP TABLE IF EXISTS `institutions`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `institutions` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `address` varchar(255) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `phone` varchar(20) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `district` varchar(50) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `type` enum('public','private') COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `created_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `ix_institutions_id` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=9 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `institutions`
--

LOCK TABLES `institutions` WRITE;
/*!40000 ALTER TABLE `institutions` DISABLE KEYS */;
INSERT INTO `institutions` VALUES (1,'上海美年大健康体检中心(小木桥分院)','徐汇区小木桥路251号天亿大厦1-3楼','64031188','徐汇区','private','2026-04-13 02:42:27'),(2,'上海美年大健康体检中心(嘉定分院)','嘉定区洪德路202号','59575300','嘉定区','private','2026-04-13 02:42:27'),(3,'上海美年大健康体检中心(齐鲁分院)','浦东新区东方路836号3-4楼','60453691','浦东新区','private','2026-04-13 02:42:27'),(4,'上海美年大健康体检中心(虹桥分院)','闵行区申滨路88号2楼','62210962','闵行区','private','2026-04-13 02:42:27'),(5,'上海美年大健康体检中心(天山分院)','长宁区天山路8号1-2楼','62900333','长宁区','private','2026-04-13 02:42:27'),(6,'上海大学校医院','宝山区上大路99号','66132000','宝山区','public','2026-04-13 02:42:27'),(7,'上海市第一人民医院','虹口区武进路85号','63240090','虹口区','public','2026-04-13 02:42:27'),(8,'复旦大学附属中山医院','徐汇区枫林路180号','64041990','徐汇区','public','2026-04-13 02:42:27');
/*!40000 ALTER TABLE `institutions` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `users`
--

DROP TABLE IF EXISTS `users`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `users` (
  `id` int NOT NULL AUTO_INCREMENT,
  `username` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL,
  `password_hash` varchar(255) COLLATE utf8mb4_unicode_ci NOT NULL,
  `real_name` varchar(50) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `gender` enum('male','female') COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `birth_date` date DEFAULT NULL,
  `phone` varchar(20) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `id_card` varchar(18) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `role` enum('user','admin') COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `created_at` datetime DEFAULT NULL,
  `updated_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `ix_users_username` (`username`),
  KEY `ix_users_id` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `users`
--

LOCK TABLES `users` WRITE;
/*!40000 ALTER TABLE `users` DISABLE KEYS */;
INSERT INTO `users` VALUES (1,'admin','$2b$12$p6JzSoid4iHVHAiOym5mDueKaRv2d7Jwx2Vqw3jd3yfKcBnw1ms3q','系统管理员','male',NULL,NULL,NULL,'admin','2026-04-13 02:42:27','2026-04-13 02:42:27'),(2,'demo','$2b$12$DT8It6BO7IEhXIXucUdaz.CKrMOgK4WfdVc2NgRzT5j5kWjRCmpCy','演示用户','male',NULL,NULL,NULL,'user','2026-04-13 02:42:27','2026-04-13 02:42:27');
/*!40000 ALTER TABLE `users` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-04-13 11:10:16
