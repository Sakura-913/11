# 药品管理仓库系统

一个基于Flask框架开发的专业药品库存管理解决方案，使用MySQL数据库，支持多仓库管理、库存预警、用户认证等功能。

## 项目特点

- 完整的药品库存管理功能
- MySQL数据库连接池（使用DBUtils）
- 用户登录注册功能
- 验证码安全验证
- 密码SHA256加密
- 会话管理
- RESTful API接口
- 响应式Web界面

## 技术栈

### 后端
- Python 3.8+
- Flask 3.0.0
- PyMySQL 1.1.0
- DBUtils 3.0.3
- Pillow 10.0.0

### 数据库
- MySQL 5.7+

## 项目结构

```
medicine_warehouse_system/
├── app.py                      # Flask主应用
├── config.py                   # 配置文件
├── auth_utils.py              # 认证工具类
├── requirements.txt            # 依赖包
├── database/
│   └── db_pool.py             # MySQL连接池
└── templates/                  # HTML模板
    ├── index.html             # 首页
    ├── news.html              # 新闻公告
    ├── medicines.html         # 药品列表
    ├── inventory.html         # 库存管理
    ├── inbound.html           # 药品入库
    ├── outbound.html          # 药品出库
    ├── records.html           # 出入库记录
    ├── about.html             # 关于系统
    ├── login.html             # 登录页面
    └── register.html          # 注册页面
```

## 数据库要求

系统需要在MySQL中预先创建以下数据表：

1. **users** - 用户表
   - id (INT, PRIMARY KEY, AUTO_INCREMENT)
   - username (VARCHAR(50), UNIQUE, NOT NULL)
   - password (VARCHAR(255), NOT NULL)
   - role (VARCHAR(20), DEFAULT 'user')
   - created_at (TIMESTAMP, DEFAULT CURRENT_TIMESTAMP)

2. **medicines** - 药品信息表
   - id (INT, PRIMARY KEY, AUTO_INCREMENT)
   - name (VARCHAR(100), NOT NULL)
   - code (VARCHAR(50), UNIQUE, NOT NULL)
   - category (VARCHAR(50), NOT NULL)
   - specification (VARCHAR(100))
   - manufacturer (VARCHAR(100))
   - unit_price (DECIMAL(10, 2))
   - unit (VARCHAR(20))
   - expiry_date (DATE)
   - storage_condition (VARCHAR(50))
   - description (TEXT)
   - created_at (TIMESTAMP, DEFAULT CURRENT_TIMESTAMP)
   - updated_at (TIMESTAMP, DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP)

3. **warehouses** - 仓库信息表
   - id (INT, PRIMARY KEY, AUTO_INCREMENT)
   - name (VARCHAR(100), NOT NULL)
   - location (VARCHAR(200))
   - capacity (INT)
   - manager (VARCHAR(50))
   - phone (VARCHAR(20))
   - created_at (TIMESTAMP, DEFAULT CURRENT_TIMESTAMP)
   - updated_at (TIMESTAMP, DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP)

4. **inventory** - 库存表
   - id (INT, PRIMARY KEY, AUTO_INCREMENT)
   - medicine_id (INT, NOT NULL)
   - warehouse_id (INT, NOT NULL)
   - quantity (INT, DEFAULT 0)
   - min_stock (INT, DEFAULT 0)
   - max_stock (INT, DEFAULT 1000)
   - updated_at (TIMESTAMP, DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP)
   - FOREIGN KEY (medicine_id) REFERENCES medicines(id) ON DELETE CASCADE
   - FOREIGN KEY (warehouse_id) REFERENCES warehouses(id) ON DELETE CASCADE
   - UNIQUE KEY uk_medicine_warehouse (medicine_id, warehouse_id)

5. **inbound_records** - 入库记录表
   - id (INT, PRIMARY KEY, AUTO_INCREMENT)
   - medicine_id (INT, NOT NULL)
   - warehouse_id (INT, NOT NULL)
   - quantity (INT, NOT NULL)
   - batch_no (VARCHAR(50))
   - supplier (VARCHAR(100))
   - operator (VARCHAR(50))
   - remark (TEXT)
   - created_at (TIMESTAMP, DEFAULT CURRENT_TIMESTAMP)
   - FOREIGN KEY (medicine_id) REFERENCES medicines(id) ON DELETE CASCADE
   - FOREIGN KEY (warehouse_id) REFERENCES warehouses(id) ON DELETE CASCADE

6. **outbound_records** - 出库记录表
   - id (INT, PRIMARY KEY, AUTO_INCREMENT)
   - medicine_id (INT, NOT NULL)
   - warehouse_id (INT, NOT NULL)
   - quantity (INT, NOT NULL)
   - receiver (VARCHAR(100))
   - purpose (VARCHAR(100))
   - operator (VARCHAR(50))
   - remark (TEXT)
   - created_at (TIMESTAMP, DEFAULT CURRENT_TIMESTAMP)
   - FOREIGN KEY (medicine_id) REFERENCES medicines(id) ON DELETE CASCADE
   - FOREIGN KEY (warehouse_id) REFERENCES warehouses(id) ON DELETE CASCADE

7. **news** - 新闻公告表
   - id (INT, PRIMARY KEY, AUTO_INCREMENT)
   - title (VARCHAR(200), NOT NULL)
   - content (TEXT)
   - author (VARCHAR(50))
   - created_at (TIMESTAMP, DEFAULT CURRENT_TIMESTAMP)

8. **operation_logs** - 操作日志表
   - id (INT, PRIMARY KEY, AUTO_INCREMENT)
   - operation_type (VARCHAR(50))
   - operation_detail (TEXT)
   - operator (VARCHAR(50))
   - created_at (TIMESTAMP, DEFAULT CURRENT_TIMESTAMP)

**注意：** 请在MySQL中直接创建上述数据表，并插入默认管理员账户：
- 用户名：admin
- 密码：admin123（明文存储）
- 角色：admin

## 安装部署

### 1. 环境准备

确保已安装以下软件：
- Python 3.8+
- MySQL 5.7+

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

### 3. 数据库配置

编辑 `config.py` 文件，修改数据库连接信息：

```python
MYSQL_HOST = 'localhost'
MYSQL_PORT = 3306
MYSQL_USER = 'root'
MYSQL_PASSWORD = 'your_password'
MYSQL_DATABASE = 'medicine_warehouse'
```

### 4. 启动应用

在PyCharm中直接运行 `app.py` 文件，或者使用命令行：

```bash
python app.py
```

然后访问 http://localhost:5000 使用系统。

## 功能说明

### 1. 用户认证
- 用户注册：支持用户名、密码注册
- 用户登录：支持用户名、密码、验证码登录
- 密码加密：使用SHA256加密存储
- 会话管理：登录后保持会话状态
- 权限控制：未登录用户自动跳转到登录页

### 2. 首页 (/)
- 系统概览
- 快速导航
- 基本统计信息

### 3. 新闻公告 (/news)
- 查看系统新闻
- 支持API接口: /news/api

### 4. 药品列表 (/medicines)
- 查看所有药品
- 按分类筛选
- 关键词搜索
- 分页显示
- 支持API接口: /medicines/api

### 5. 库存管理 (/inventory)
- 查看库存信息
- 按仓库筛选
- 按药品筛选
- 库存状态显示（正常/库存不足/库存充足）
- 支持API接口: /inventory/api

### 6. 药品入库 (/inbound)
- 选择药品和仓库
- 输入入库数量
- 记录批次号、供应商等信息
- 自动更新库存

### 7. 药品出库 (/outbound)
- 选择药品和仓库
- 输入出库数量
- 记录接收方、用途等信息
- 自动扣减库存

### 8. 出入库记录 (/records)
- 查看入库记录
- 查看出库记录
- 分页显示
- 支持API接口: /records/api

### 9. 关于系统 (/about)
- 系统介绍
- 技术架构
- 功能说明

## API接口

所有API接口返回JSON格式数据，格式如下：

```json
{
  "success": true,
  "data": {...}
}
```

### 主要API接口

- `GET /news/api` - 获取新闻列表
- `GET /medicines/api` - 获取药品列表（支持分页和筛选）
- `GET /inventory/api` - 获取库存列表（支持分页和筛选）
- `POST /inbound` - 药品入库
- `POST /outbound` - 药品出库
- `GET /records/api` - 获取出入库记录（支持分页）
- `POST /login` - 用户登录
- `POST /register` - 用户注册
- `GET /captcha` - 获取验证码图片

## 扩展性

系统设计具有良好的扩展性，未来可以：

1. **分布式部署**
   - 将各路由应用分解到各服务端
   - 通过接口进行调用

2. **负载均衡**
   - 使用Nginx配置多服务器访问
   - 实现负载均衡

3. **功能扩展**
   - 添加用户权限管理
   - 添加角色管理
   - 集成第三方服务（短信、邮件等）
   - 开发移动端应用

## 注意事项

1. 首次运行前请确保MySQL服务已启动
2. 请在MySQL中预先创建所有必需的数据表
3. 请根据实际情况修改 `config.py` 中的配置信息
4. 建议在生产环境中修改 `app.secret_key`
5. 定期备份数据库数据

## 许可证

MIT License

## 联系方式

如有问题或建议，请联系项目维护者。
