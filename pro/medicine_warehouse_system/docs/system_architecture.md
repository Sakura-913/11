# 药品仓库管理系统架构设计图

```mermaid
flowchart TD
    subgraph 用户层
        A[用户浏览器] -->|HTTP请求| B[前端界面]
        B -->|展示数据| A
    end
    
    subgraph 前端层
        B[前端界面]
        C[Bootstrap框架]
        D[HTML/CSS/JavaScript]
        B --> C
        C --> D
    end
    
    subgraph 网络通信层
        E[HTTP协议]
        F[RESTful API]
        D -->|API调用| E
        E -->|请求转发| F
        F -->|响应返回| E
        E -->|数据返回| D
    end
    
    subgraph 后端层
        G[Flask框架]
        H[业务逻辑处理]
        I[用户认证模块]
        J[药品管理模块]
        K[库存管理模块]
        L[出入库管理模块]
        M[记录查询模块]
        N[数据导出模块]
        
        F --> G
        G --> H
        H --> I
        H --> J
        H --> K
        H --> L
        H --> M
        H --> N
    end
    
    subgraph 数据访问层
        O[数据库连接池]
        P[SQLAlchemy ORM]
        I --> O
        J --> O
        K --> O
        L --> O
        M --> O
        N --> O
        O --> P
    end
    
    subgraph 数据存储层
        Q[(MySQL数据库)]
        P -->|读写操作| Q
        Q -->|数据返回| P
    end
```

## 架构分层说明

### 1. 用户层
- 用户通过浏览器访问系统
- 支持主流浏览器（Chrome、Firefox、Safari等）

### 2. 前端层
- 使用Bootstrap框架构建响应式界面
- HTML/CSS/JavaScript实现界面交互
- 提供用户友好的操作体验

### 3. 网络通信层
- HTTP协议进行数据传输
- RESTful API设计规范
- 支持请求和响应的双向通信

### 4. 后端层
- Flask框架作为核心Web框架
- 用户认证模块：处理登录、注册等功能
- 药品管理模块：药品信息的增删改查
- 库存管理模块：库存状态监控和预警
- 出入库管理模块：处理药品入库和出库操作
- 记录查询模块：查询出入库历史记录
- 数据导出模块：导出Excel格式数据

### 5. 数据访问层
- 数据库连接池管理数据库连接
- SQLAlchemy ORM进行数据访问
- 提供高效的数据操作接口

### 6. 数据存储层
- MySQL数据库存储所有业务数据
- 包含用户表、药品表、仓库表、库存表、出入库记录表

## 架构特点

1. **分层架构**：清晰的层次划分，便于维护和扩展
2. **松耦合**：各层之间通过接口交互，降低依赖
3. **可扩展性**：支持功能模块的灵活添加和修改
4. **稳定性**：数据库连接池保证系统稳定运行
5. **安全性**：用户认证模块保障系统安全

---

## 简化版架构图（增强版）

```mermaid
flowchart LR
    subgraph 用户层
        A[用户]
    end
    
    subgraph 前端展示层
        B[前端界面]
        C[Bootstrap 5]
        D[HTML5/CSS3/JS]
        E[响应式设计]
    end
    
    subgraph 后端服务层
        F[Flask框架]
        G[用户认证模块]
        H[药品管理模块]
        I[库存管理模块]
        J[出入库管理模块]
        K[数据导出模块]
    end
    
    subgraph 数据存储层
        L[(MySQL数据库)]
        M[用户表]
        N[药品表]
        O[库存表]
        P[出入库记录表]
    end
    
    A -->|HTTP请求| B
    B --> C
    B --> D
    B --> E
    
    B -->|RESTful API| F
    F --> G
    F --> H
    F --> I
    F --> J
    F --> K
    
    G -->|查询/写入| L
    H -->|查询/写入| L
    I -->|查询/写入| L
    J -->|查询/写入| L
    K -->|查询| L
    
    L --> M
    L --> N
    L --> O
    L --> P
    
    style A fill:#f9f,stroke:#333,stroke-width:2px
    style B fill:#bbf,stroke:#333,stroke-width:2px
    style F fill:#bfb,stroke:#333,stroke-width:2px
    style L fill:#fbb,stroke:#333,stroke-width:2px
```

### 增强版架构图说明

**用户层**
- 用户通过浏览器访问系统
- 支持多设备访问（PC、平板、手机）

**前端展示层**
- 基于Bootstrap 5构建响应式界面
- 使用HTML5/CSS3/JavaScript实现交互功能
- 响应式设计确保在不同设备上良好显示

**后端服务层**
- Flask框架作为核心Web框架
- 用户认证模块：处理登录、注册、权限验证
- 药品管理模块：药品信息的增删改查、分类管理
- 库存管理模块：库存状态监控、预警提醒
- 出入库管理模块：药品入库、出库操作处理
- 数据导出模块：导出Excel格式报表

**数据存储层**
- MySQL数据库作为核心数据存储
- 用户表：存储用户账号信息
- 药品表：存储药品详细信息
- 库存表：存储实时库存数据
- 出入库记录表：记录所有出入库操作

**数据流向**
1. 用户发起HTTP请求
2. 前端界面处理请求并调用后端API
3. 后端业务模块处理逻辑
4. 通过SQL操作与数据库交互
5. 数据库返回查询结果
6. 后端返回响应数据
7. 前端展示处理结果给用户

## 模块关系图

```mermaid
graph TB
    subgraph 用户认证
        A[登录]
        B[注册]
        C[退出]
    end
    
    subgraph 药品管理
        D[药品信息管理]
        E[药品分类管理]
    end
    
    subgraph 库存管理
        F[库存查询]
        G[库存预警]
    end
    
    subgraph 出入库管理
        H[药品入库]
        I[药品出库]
    end
    
    subgraph 数据查询
        J[出入库记录查询]
        K[数据导出]
    end
    
    A --> D
    A --> F
    A --> H
    A --> J
    
    B --> D
    E --> D
    H --> F
    I --> F
    J --> K
```