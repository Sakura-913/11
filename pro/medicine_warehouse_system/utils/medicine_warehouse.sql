medicine_warehouse.sql# Host: localhost  (Version 5.7.3-m13-log)
# Date: 2026-03-07 18:38:28
# Generator: MySQL-Front 6.1  (Build 1.26)


#
# Structure for table "medicines"
#

DROP TABLE IF EXISTS `medicines`;
CREATE TABLE `medicines` (
  `id` int(11) NOT NULL AUTO_INCREMENT COMMENT '药品ID',
  `name` varchar(100) NOT NULL COMMENT '药品名称',
  `code` varchar(50) NOT NULL COMMENT '药品编码',
  `category` varchar(50) NOT NULL COMMENT '药品分类',
  `specification` varchar(100) DEFAULT NULL COMMENT '规格',
  `manufacturer` varchar(100) DEFAULT NULL COMMENT '生产厂家',
  `unit_price` decimal(10,2) DEFAULT NULL COMMENT '单价',
  `unit` varchar(20) DEFAULT NULL COMMENT '单位（盒、瓶、支等）',
  `expiry_date` date DEFAULT NULL COMMENT '有效期',
  `storage_condition` varchar(50) DEFAULT NULL COMMENT '存储条件',
  `description` text COMMENT '药品描述',
  `created_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `updated_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
  PRIMARY KEY (`id`),
  UNIQUE KEY `code` (`code`),
  KEY `idx_code` (`code`),
  KEY `idx_category` (`category`),
  KEY `idx_name` (`name`)
) ENGINE=InnoDB AUTO_INCREMENT=11 DEFAULT CHARSET=utf8 COMMENT='药品信息表';

#
# Data for table "medicines"
#

INSERT INTO `medicines` VALUES (1,'阿莫西林胶囊','MED001','抗生素','0.25g*24粒/盒','华北制药',15.80,'盒','2025-12-31','常温','广谱抗生素，用于治疗敏感菌感染','2026-03-04 19:39:33','2026-03-04 19:39:33'),(2,'布洛芬缓释胶囊','MED002','解热镇痛','0.3g*20粒/盒','中美史克',22.50,'盒','2026-06-30','常温','用于缓解轻至中度疼痛和发热','2026-03-04 19:39:33','2026-03-04 19:39:33'),(3,'头孢拉定胶囊','MED003','抗生素','0.25g*24粒/盒','扬子江药业',18.60,'盒','2025-08-15','阴凉','第一代头孢菌素，用于敏感菌感染','2026-03-04 19:39:33','2026-03-04 19:39:33'),(4,'维生素C片','MED004','维生素','100mg*100片/瓶','汤臣倍健',25.00,'瓶','2026-12-31','常温','补充维生素C，增强免疫力','2026-03-04 19:39:33','2026-03-04 19:39:33'),(5,'复方甘草片','MED005','止咳平喘','100片/瓶','同仁堂',8.50,'瓶','2025-10-20','常温','用于镇咳祛痰','2026-03-04 19:39:33','2026-03-04 19:39:33'),(6,'奥美拉唑肠溶胶囊','MED006','消化系统','20mg*14粒/盒','阿斯利康',35.80,'盒','2026-03-15','常温','用于治疗胃溃疡、十二指肠溃疡','2026-03-04 19:39:33','2026-03-04 19:39:33'),(7,'阿托伐他汀钙片','MED007','心血管','20mg*7片/盒','辉瑞制药',45.60,'盒','2026-09-30','常温','用于治疗高胆固醇血症','2026-03-04 19:39:33','2026-03-04 19:39:33'),(8,'蒙脱石散','MED008','消化系统','3g*10袋/盒','思密达',12.30,'盒','2027-01-15','常温','用于成人及儿童急、慢性腹泻','2026-03-04 19:39:33','2026-03-04 19:39:33'),(9,'氯雷他定片','MED009','抗过敏','10mg*6片/盒','开瑞坦',28.90,'盒','2026-04-20','常温','用于缓解过敏性鼻炎症状','2026-03-04 19:39:33','2026-03-04 19:39:33'),(10,'硝苯地平缓释片','MED010','心血管','30mg*7片/盒','拜耳',32.50,'盒','2026-07-10','常温','用于治疗高血压、心绞痛','2026-03-04 19:39:33','2026-03-04 19:39:33');

#
# Structure for table "news"
#

DROP TABLE IF EXISTS `news`;
CREATE TABLE `news` (
  `id` int(11) NOT NULL AUTO_INCREMENT COMMENT '新闻ID',
  `title` varchar(200) NOT NULL COMMENT '新闻标题',
  `content` text COMMENT '新闻内容',
  `author` varchar(50) DEFAULT NULL COMMENT '作者',
  `created_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '发布时间',
  PRIMARY KEY (`id`),
  KEY `idx_created_at` (`created_at`)
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=utf8 COMMENT='新闻公告表';

#
# Data for table "news"
#

INSERT INTO `news` VALUES (1,'系统上线通知','药品管理仓库系统正式上线，欢迎使用！','系统管理员','2026-03-04 19:39:56'),(2,'库存预警通知','部分药品库存低于最小库存，请及时补货。','仓库管理员','2026-03-04 19:39:56'),(3,'系统维护通知','系统将于本周六凌晨2点进行维护，预计维护时间2小时。','技术部','2026-03-04 19:39:56'),(4,'新功能发布','新增药品分类统计功能，支持按分类查看药品库存情况。','开发团队','2026-03-04 19:39:56'),(5,'安全提醒','请各位用户定期修改密码，确保账户安全。','安全管理员','2026-03-04 19:39:56');

#
# Structure for table "operation_logs"
#

DROP TABLE IF EXISTS `operation_logs`;
CREATE TABLE `operation_logs` (
  `id` int(11) NOT NULL AUTO_INCREMENT COMMENT '日志ID',
  `operation_type` varchar(50) DEFAULT NULL COMMENT '操作类型',
  `operation_detail` text COMMENT '操作详情',
  `operator` varchar(50) DEFAULT NULL COMMENT '操作员',
  `created_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '操作时间',
  PRIMARY KEY (`id`),
  KEY `idx_created_at` (`created_at`),
  KEY `idx_operation_type` (`operation_type`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COMMENT='操作日志表';

#
# Data for table "operation_logs"
#


#
# Structure for table "users"
#

DROP TABLE IF EXISTS `users`;
CREATE TABLE `users` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `username` varchar(50) NOT NULL,
  `password` varchar(255) NOT NULL,
  `role` varchar(20) DEFAULT 'user',
  `created_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  UNIQUE KEY `username` (`username`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8;

#
# Data for table "users"
#

INSERT INTO `users` VALUES (1,'Sakura913','123456','user','2026-03-05 19:54:47'),(2,'qwe123','scrypt:32768:8:1$hq5tSVD8IDxaUqfD$849c58f3ee70de7c4be33d4e38b3c3a7f24cdcd4d59d8a7927e28124740746e34f5fea7595269b1f7131898f0fd359698287d4f19b987c2fc66ded8ff839321c','user','2026-03-07 17:36:56'),(3,'szj','scrypt:32768:8:1$mAfFHCfuUIRDZl8x$23f4511a7a0f103c0fed7cb55c34268f9b3a203b85647b665a6eaf408c4f45052935a39f24019638b1acbb8333a3bb238f8b07be65539d7f3cdd21738728919d','user','2026-03-07 17:57:30'),(4,'qweqwe','scrypt:32768:8:1$3TmwCMp6USUJZMK1$a7e09022eb80832de0a0439e19c149b447dc18fef5ebfd786f886bd89cd9e2d7e32ac2a445ef367492b6b719c34a32159b97490c5d1d3e79b3a57a7c9caca52c','user','2026-03-07 18:01:52');

#
# Structure for table "warehouses"
#

DROP TABLE IF EXISTS `warehouses`;
CREATE TABLE `warehouses` (
  `id` int(11) NOT NULL AUTO_INCREMENT COMMENT '仓库ID',
  `name` varchar(100) NOT NULL COMMENT '仓库名称',
  `location` varchar(200) DEFAULT NULL COMMENT '仓库位置',
  `capacity` int(11) DEFAULT NULL COMMENT '仓库容量',
  `manager` varchar(50) DEFAULT NULL COMMENT '负责人',
  `phone` varchar(20) DEFAULT NULL COMMENT '联系电话',
  `created_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `updated_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
  PRIMARY KEY (`id`),
  KEY `idx_name` (`name`)
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=utf8 COMMENT='仓库信息表';

#
# Data for table "warehouses"
#

INSERT INTO `warehouses` VALUES (1,'主仓库','北京市朝阳区药品产业园1号',10000,'张三','13800138001','2026-03-04 19:39:37','2026-03-04 19:39:37'),(2,'分仓库A','上海市浦东新区药品物流中心',5000,'李四','13800138002','2026-03-04 19:39:37','2026-03-04 19:39:37'),(3,'分仓库B','广州市白云区医药园区',3000,'王五','13800138003','2026-03-04 19:39:37','2026-03-04 19:39:37'),(4,'冷链仓库','深圳市南山区冷链物流园',2000,'赵六','13800138004','2026-03-04 19:39:37','2026-03-04 19:39:37');

#
# Structure for table "outbound_records"
#

DROP TABLE IF EXISTS `outbound_records`;
CREATE TABLE `outbound_records` (
  `id` int(11) NOT NULL AUTO_INCREMENT COMMENT '出库记录ID',
  `medicine_id` int(11) NOT NULL COMMENT '药品ID',
  `warehouse_id` int(11) NOT NULL COMMENT '仓库ID',
  `quantity` int(11) NOT NULL COMMENT '出库数量',
  `receiver` varchar(100) DEFAULT NULL COMMENT '接收方',
  `purpose` varchar(100) DEFAULT NULL COMMENT '出库用途',
  `operator` varchar(50) DEFAULT NULL COMMENT '操作员',
  `remark` text COMMENT '备注',
  `created_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '出库时间',
  PRIMARY KEY (`id`),
  KEY `idx_medicine` (`medicine_id`),
  KEY `idx_warehouse` (`warehouse_id`),
  KEY `idx_created_at` (`created_at`),
  CONSTRAINT `outbound_records_ibfk_1` FOREIGN KEY (`medicine_id`) REFERENCES `medicines` (`id`) ON DELETE CASCADE,
  CONSTRAINT `outbound_records_ibfk_2` FOREIGN KEY (`warehouse_id`) REFERENCES `warehouses` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8 COMMENT='出库记录表';

#
# Data for table "outbound_records"
#

INSERT INTO `outbound_records` VALUES (1,1,1,343,'qw','qw','qq','qq','2026-03-04 19:54:12');

#
# Structure for table "inbound_records"
#

DROP TABLE IF EXISTS `inbound_records`;
CREATE TABLE `inbound_records` (
  `id` int(11) NOT NULL AUTO_INCREMENT COMMENT '入库记录ID',
  `medicine_id` int(11) NOT NULL COMMENT '药品ID',
  `warehouse_id` int(11) NOT NULL COMMENT '仓库ID',
  `quantity` int(11) NOT NULL COMMENT '入库数量',
  `batch_no` varchar(50) DEFAULT NULL COMMENT '批次号',
  `supplier` varchar(100) DEFAULT NULL COMMENT '供应商',
  `operator` varchar(50) DEFAULT NULL COMMENT '操作员',
  `remark` text COMMENT '备注',
  `created_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '入库时间',
  PRIMARY KEY (`id`),
  KEY `idx_medicine` (`medicine_id`),
  KEY `idx_warehouse` (`warehouse_id`),
  KEY `idx_created_at` (`created_at`),
  CONSTRAINT `inbound_records_ibfk_1` FOREIGN KEY (`medicine_id`) REFERENCES `medicines` (`id`) ON DELETE CASCADE,
  CONSTRAINT `inbound_records_ibfk_2` FOREIGN KEY (`warehouse_id`) REFERENCES `warehouses` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8 COMMENT='入库记录表';

#
# Data for table "inbound_records"
#

INSERT INTO `inbound_records` VALUES (1,1,1,12,'121212','12','12','12','2026-03-04 19:53:08'),(2,1,1,600,'11','11','11','11','2026-03-04 19:53:44'),(3,3,1,100,'11','11','11','11','2026-03-07 18:14:40');

#
# Structure for table "inventory"
#

DROP TABLE IF EXISTS `inventory`;
CREATE TABLE `inventory` (
  `id` int(11) NOT NULL AUTO_INCREMENT COMMENT '库存ID',
  `medicine_id` int(11) NOT NULL COMMENT '药品ID',
  `warehouse_id` int(11) NOT NULL COMMENT '仓库ID',
  `quantity` int(11) DEFAULT '0' COMMENT '库存数量',
  `min_stock` int(11) DEFAULT '0' COMMENT '最小库存预警',
  `max_stock` int(11) DEFAULT '1000' COMMENT '最大库存',
  `updated_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
  PRIMARY KEY (`id`),
  UNIQUE KEY `uk_medicine_warehouse` (`medicine_id`,`warehouse_id`),
  KEY `idx_medicine` (`medicine_id`),
  KEY `idx_warehouse` (`warehouse_id`),
  CONSTRAINT `inventory_ibfk_1` FOREIGN KEY (`medicine_id`) REFERENCES `medicines` (`id`) ON DELETE CASCADE,
  CONSTRAINT `inventory_ibfk_2` FOREIGN KEY (`warehouse_id`) REFERENCES `warehouses` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=15 DEFAULT CHARSET=utf8 COMMENT='库存表';

#
# Data for table "inventory"
#

INSERT INTO `inventory` VALUES (1,1,1,769,100,1000,'2026-03-04 19:54:12'),(2,2,1,300,50,800,'2026-03-04 19:39:45'),(3,3,1,300,50,500,'2026-03-07 18:14:40'),(4,4,1,800,100,1500,'2026-03-04 19:39:45'),(5,5,1,600,100,1200,'2026-03-04 19:39:45'),(6,1,2,200,50,500,'2026-03-04 19:39:45'),(7,2,2,150,30,400,'2026-03-04 19:39:45'),(8,6,3,100,20,300,'2026-03-04 19:39:45'),(9,7,3,80,20,200,'2026-03-04 19:39:45'),(10,8,4,50,10,100,'2026-03-04 19:39:45'),(11,9,4,60,15,150,'2026-03-04 19:39:45'),(12,10,4,40,10,100,'2026-03-04 19:39:45');

#
# Procedure "sp_get_medicine_stock"
#

DROP PROCEDURE IF EXISTS `sp_get_medicine_stock`;
CREATE PROCEDURE `sp_get_medicine_stock`(IN p_medicine_id INT)
BEGIN
            SELECT 
                m.id,
                m.name,
                m.code,
                m.category,
                m.specification,
                m.unit_price,
                w.name AS warehouse_name,
                i.quantity,
                i.min_stock,
                i.max_stock,
                CASE 
                    WHEN i.quantity <= i.min_stock THEN '库存不足'
                    WHEN i.quantity >= i.max_stock THEN '库存充足'
                    ELSE '正常'
                END AS stock_status
            FROM medicines m
            LEFT JOIN inventory i ON m.id = i.medicine_id
            LEFT JOIN warehouses w ON i.warehouse_id = w.id
            WHERE m.id = p_medicine_id OR p_medicine_id IS NULL;
        END;

#
# Procedure "sp_medicine_inbound"
#

DROP PROCEDURE IF EXISTS `sp_medicine_inbound`;
CREATE PROCEDURE `sp_medicine_inbound`(
            IN p_medicine_id INT,
            IN p_warehouse_id INT,
            IN p_quantity INT,
            IN p_batch_no VARCHAR(50),
            IN p_supplier VARCHAR(100),
            IN p_operator VARCHAR(50),
            IN p_remark TEXT
        )
BEGIN
            DECLARE EXIT HANDLER FOR SQLEXCEPTION
            BEGIN
                ROLLBACK;
                SELECT '入库失败' AS result;
            END;
            
            START TRANSACTION;
            
            INSERT INTO inbound_records (medicine_id, warehouse_id, quantity, batch_no, supplier, operator, remark)
            VALUES (p_medicine_id, p_warehouse_id, p_quantity, p_batch_no, p_supplier, p_operator, p_remark);
            
            INSERT INTO inventory (medicine_id, warehouse_id, quantity)
            VALUES (p_medicine_id, p_warehouse_id, p_quantity)
            ON DUPLICATE KEY UPDATE quantity = quantity + p_quantity;
            
            COMMIT;
            SELECT '入库成功' AS result;
        END;

#
# Procedure "sp_medicine_outbound"
#

DROP PROCEDURE IF EXISTS `sp_medicine_outbound`;
CREATE PROCEDURE `sp_medicine_outbound`(
            IN p_medicine_id INT,
            IN p_warehouse_id INT,
            IN p_quantity INT,
            IN p_receiver VARCHAR(100),
            IN p_purpose VARCHAR(100),
            IN p_operator VARCHAR(50),
            IN p_remark TEXT
        )
BEGIN
            DECLARE v_current_stock INT;
            DECLARE EXIT HANDLER FOR SQLEXCEPTION
            BEGIN
                ROLLBACK;
                SELECT '出库失败' AS result;
            END;
            
            START TRANSACTION;
            
            SELECT quantity INTO v_current_stock
            FROM inventory
            WHERE medicine_id = p_medicine_id AND warehouse_id = p_warehouse_id;
            
            IF v_current_stock IS NULL OR v_current_stock < p_quantity THEN
                ROLLBACK;
                SELECT '库存不足' AS result;
            ELSE
                INSERT INTO outbound_records (medicine_id, warehouse_id, quantity, receiver, purpose, operator, remark)
                VALUES (p_medicine_id, p_warehouse_id, p_quantity, p_receiver, p_purpose, p_operator, p_remark);
                
                UPDATE inventory
                SET quantity = quantity - p_quantity
                WHERE medicine_id = p_medicine_id AND warehouse_id = p_warehouse_id;
                
                COMMIT;
                SELECT '出库成功' AS result;
            END IF;
        END;
