-- Falldown device table for the Python backend.
-- Run this in the same MySQL database configured by MYSQL_DATABASE.

CREATE TABLE IF NOT EXISTS `falldown_device` (
  `Id` bigint NOT NULL AUTO_INCREMENT,
  `DeviceCode` varchar(128) DEFAULT NULL COMMENT 'device code',
  `Status` varchar(1) DEFAULT NULL COMMENT '0 normal, 1 disabled',
  `Model` varchar(128) DEFAULT NULL COMMENT 'model',
  `ContactPhones` varchar(255) DEFAULT NULL COMMENT 'contact phones',
  `Phone` varchar(100) DEFAULT NULL COMMENT 'device phone',
  `Flag` varchar(128) DEFAULT NULL COMMENT 'delete flag',
  `CreateBy` varchar(128) DEFAULT NULL,
  `CreateTime` datetime DEFAULT NULL,
  `UpdateBy` varchar(128) DEFAULT NULL,
  `UpdateTime` datetime DEFAULT NULL,
  `DeleteTime` datetime DEFAULT NULL,
  `Remark` varchar(255) DEFAULT NULL,
  PRIMARY KEY (`Id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

INSERT INTO `falldown_device`
  (`DeviceCode`, `Status`, `Model`, `ContactPhones`, `Phone`, `Flag`, `CreateBy`, `CreateTime`, `UpdateBy`, `UpdateTime`, `DeleteTime`, `Remark`)
SELECT
  'FD-001', '0', 'fall-alarm-v1', '13812345678', '13812344378', NULL, 'system', NOW(), NULL, NULL, NULL, 'sample falldown alarm device'
WHERE NOT EXISTS (
  SELECT 1 FROM `falldown_device` WHERE `DeviceCode` = 'FD-001'
);
