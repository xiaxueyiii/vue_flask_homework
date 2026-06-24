CREATE TABLE IF NOT EXISTS `research_paper` (
  `Id` int NOT NULL AUTO_INCREMENT COMMENT '论文ID',
  `Title` varchar(245) DEFAULT NULL COMMENT '论文题目',
  `Author` varchar(45) DEFAULT NULL COMMENT '作者',
  `Type` varchar(45) DEFAULT NULL COMMENT '论文类型',
  `Code` varchar(45) DEFAULT NULL COMMENT '论文编号',
  `PublishDate` datetime DEFAULT NULL COMMENT '发表日期',
  `Journal` varchar(255) DEFAULT NULL COMMENT '期刊或会议',
  `Orgnization` varchar(45) DEFAULT NULL COMMENT '所属单位',
  `Level` varchar(45) DEFAULT NULL COMMENT '论文级别',
  `Status` varchar(32) DEFAULT NULL COMMENT '状态',
  `CreditScore` decimal(10,2) DEFAULT NULL COMMENT '业绩点',
  `Remark` varchar(255) DEFAULT NULL COMMENT '备注',
  `CreateBy` varchar(64) DEFAULT NULL COMMENT '创建者',
  `CreateTime` datetime DEFAULT NULL COMMENT '创建时间',
  `UpdateBy` varchar(64) DEFAULT NULL COMMENT '更新者',
  `UpdateTime` datetime DEFAULT NULL COMMENT '更新时间',
  `DeleteTime` datetime DEFAULT NULL COMMENT '删除时间',
  PRIMARY KEY (`Id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci COMMENT='科研论文表';

SET @schema_name = DATABASE();
SET @sql = (
  SELECT IF(
    COUNT(*) = 0,
    'ALTER TABLE `research_paper` ADD COLUMN `Status` varchar(32) DEFAULT NULL COMMENT ''状态''',
    'SELECT 1'
  )
  FROM information_schema.COLUMNS
  WHERE TABLE_SCHEMA = @schema_name AND TABLE_NAME = 'research_paper' AND COLUMN_NAME = 'Status'
);
PREPARE stmt FROM @sql;
EXECUTE stmt;
DEALLOCATE PREPARE stmt;

SET @sql = (
  SELECT IF(
    COUNT(*) = 0,
    'ALTER TABLE `research_paper` ADD COLUMN `CreditScore` decimal(10,2) DEFAULT NULL COMMENT ''业绩点''',
    'SELECT 1'
  )
  FROM information_schema.COLUMNS
  WHERE TABLE_SCHEMA = @schema_name AND TABLE_NAME = 'research_paper' AND COLUMN_NAME = 'CreditScore'
);
PREPARE stmt FROM @sql;
EXECUTE stmt;
DEALLOCATE PREPARE stmt;

SET @sql = (
  SELECT IF(
    COUNT(*) = 0,
    'ALTER TABLE `research_paper` ADD COLUMN `Remark` varchar(255) DEFAULT NULL COMMENT ''备注''',
    'SELECT 1'
  )
  FROM information_schema.COLUMNS
  WHERE TABLE_SCHEMA = @schema_name AND TABLE_NAME = 'research_paper' AND COLUMN_NAME = 'Remark'
);
PREPARE stmt FROM @sql;
EXECUTE stmt;
DEALLOCATE PREPARE stmt;

ALTER TABLE `research_paper` MODIFY COLUMN `Journal` varchar(255) DEFAULT NULL COMMENT '期刊或会议';

CREATE TABLE IF NOT EXISTS `research_credit` (
  `Id` bigint NOT NULL AUTO_INCREMENT COMMENT '业绩点ID',
  `TeacherName` varchar(128) DEFAULT NULL COMMENT '教师姓名',
  `CreditType` varchar(64) DEFAULT NULL COMMENT '成果类型',
  `SourceTitle` varchar(255) DEFAULT NULL COMMENT '成果名称',
  `CreditScore` decimal(10,2) DEFAULT NULL COMMENT '业绩点',
  `CreditDate` datetime DEFAULT NULL COMMENT '认定日期',
  `AuditStatus` varchar(32) DEFAULT NULL COMMENT '审核状态',
  `Remark` varchar(255) DEFAULT NULL COMMENT '备注',
  `CreateBy` varchar(64) DEFAULT NULL COMMENT '创建者',
  `CreateTime` datetime DEFAULT NULL COMMENT '创建时间',
  `UpdateBy` varchar(64) DEFAULT NULL COMMENT '更新者',
  `UpdateTime` datetime DEFAULT NULL COMMENT '更新时间',
  `DeleteTime` datetime DEFAULT NULL COMMENT '删除时间',
  PRIMARY KEY (`Id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci COMMENT='科研业绩点表';
