# 体检评价与健康档案系统

基于 Vue 3 + Element Plus + FastAPI 的体检报告管理系统。数据库采用 **腾讯云 TDSQL-C MySQL 版**（兼容 MySQL 协议），亦可在本地 MySQL 上开发调试。

## 系统功能

- **用户注册/登录** — 用户名密码方式
- **体检报告管理** — 手动录入体检数据，查看历史报告
- **跨机构支持** — 支持不同体检机构的报告统一管理
- **数据可视化** — 折线图 + 柱状图展示各指标趋势变化
- **亲属绑定** — 绑定亲属账号，查看家人体检数据
- **管理员后台** — 用户管理、机构管理、体检项目管理
- **异常提醒** — 自动判断指标是否超出参考范围

## 环境要求

| 软件 | 版本要求 |
|------|---------|
| Python | 3.9+ |
| Node.js | 18+ |
| npm | 9+ |
| 数据库 | **腾讯云 TDSQL-C MySQL 版**（推荐），或本地 MySQL 5.7+ / 8.0+ |

## 快速开始（概览）

1. 在腾讯云创建 TDSQL-C 实例并导入数据（见下文「腾讯云 TDSQL 配置指南」）
2. 配置 `backend/.env` 连接云数据库
3. 安装依赖并启动后端、前端
4. 浏览器访问 http://localhost:5173

---

## 腾讯云 TDSQL 配置指南

本项目生产环境使用 **TDSQL-C MySQL 版**（控制台路径：**关系型数据库 TDSQL → 云原生数据库 TDSQL-C → TDSQL-C MySQL 版**）。TDSQL 兼容 MySQL 协议，后端仍使用 `PyMySQL` + SQLAlchemy，**无需修改业务代码**。

### 一、购买与创建实例

1. 登录 [腾讯云控制台](https://console.cloud.tencent.com/)，进入 **TDSQL-C MySQL 版**，点击 **新建/购买**。
2. 建议配置（课程/演示场景）：
   - **数据库版本**：MySQL 8.0
   - **数据库形态**：Serverless（按量计费，不用时可暂停/退还）
   - **表名大小写敏感**：选 **不敏感**（`lower_case_table_names = 1`，与 Windows 本地 MySQL 一致；**创建后不可修改**）
   - **字符集**：`utf8mb4`
3. 记录实例 **root 密码**（购买时设置，后续可在「账号管理」重置）。

> **不要选**：分布式 TDSQL / TDSQL Boundless（本项目不需要分库分表）。

### 二、创建数据库

实例状态为 **运行中** 后，进入集群 → **数据库管理** → **创建数据库**：

| 项 | 值 |
|----|-----|
| 数据库名 | `health_archive` |
| 字符集 | `utf8mb4` |

云数据库账号通常**没有** `CREATE DATABASE` 权限，须在控制台先建好库，应用侧配置 `DB_SKIP_CREATE_DATABASE=true`。

### 三、账号与安全组

#### 账号管理

进入 **账号管理**。若仅有一个 **`root`** 账号（主机 `%`），本机连接时使用 **root** 即可。

| 项 | 说明 |
|----|------|
| 账号名 | `root`（以控制台为准） |
| 主机 | `%`（允许外网 IP 连接，本机开发必选） |
| 密码 | 购买或重置时设置的密码 |

如需单独业务账号，可 **创建账号**（如 `health_user`），主机选 **所有 IP（%）**，并授权 `health_archive` 库的读写及 DDL 权限。

#### 连接地址（重要）

在 **集群详情** 中查看：

| 类型 | 用途 | 示例 |
|------|------|------|
| **外网地址** | 本机 Windows 开发 | `sh-cynosdbmysql-grp-xxxx.sql.tencentcdb.com` |
| **外网端口** | 与主机配套使用 | 常为 `22521`（**以控制台为准，不是 3306**） |
| **内网地址** | 后端部署在腾讯云同 VPC | 如 `172.17.0.13:3306` |

本机跑后端/导入数据时，必须使用 **外网地址 + 外网端口**。

#### 安全组

**安全组** → 入站规则：放行 **TCP 外网端口**（如 `22521`），来源为本机公网 IP（测试可临时放宽，用后收紧）。

并确认已 **开启外网地址**（实例/网络相关设置中）。

### 四、配置 `backend/.env`

复制模板并修改：

```bash
# Windows PowerShell
copy backend\.env.example backend\.env
```

`backend/.env` 示例（请替换为你的外网地址、端口、密码）：

```env
DB_HOST=sh-cynosdbmysql-grp-opgxlo1c.sql.tencentcdb.com
DB_PORT=22521
DB_USER=root
DB_PASSWORD=你的TDSQL密码
DB_NAME=health_archive
DB_SKIP_CREATE_DATABASE=true
```

可选（外网强制 SSL 时）：

```env
DB_SSL=true
DB_SSL_CA=C:\path\to\TencentDB-SSL-CA.pem
```

### 五、导入演示数据（推荐）

项目已提供 `database/dump.sql`（含 5 份体检报告），并已去除云库不支持的语句（如 `SQL_LOG_BIN`、GTID 等）。

**先测试连接**（将主机、端口、密码换成你的）：

```powershell
cd health-archive-main
mysql -h sh-cynosdbmysql-grp-opgxlo1c.sql.tencentcdb.com -P 22521 -u root -p你的密码 -e "SELECT VERSION();"
```

连接成功后导入（Windows 请用 `cmd` 重定向）：

```powershell
cmd /c "mysql -h sh-cynosdbmysql-grp-opgxlo1c.sql.tencentcdb.com -P 22521 -u root -p你的密码 health_archive < database\dump.sql"
```

验证：

```powershell
mysql -h sh-cynosdbmysql-grp-opgxlo1c.sql.tencentcdb.com -P 22521 -u root -p你的密码 -e "USE health_archive; SHOW TABLES; SELECT COUNT(*) FROM checkup_reports;"
```

应看到约 7 张表，`checkup_reports` 为 **5** 条。

**Mac/Linux：**

```bash
mysql -h <外网主机> -P <外网端口> -u root -p -e "SELECT VERSION();"
mysql -h <外网主机> -P <外网端口> -u root -p health_archive < database/dump.sql
```

也可在控制台点击 **登录**，使用 DMC 图形化导入 `dump.sql`。

### 六、备选：脚本初始化（无演示报告）

不导入 `dump.sql` 时，可在配置好 `.env` 后执行：

```bash
cd backend
python -m venv venv
# Windows: venv\Scripts\activate
# Mac/Linux: source venv/bin/activate
pip install -r requirements.txt
python -m app.init_data
```

需已设置 `DB_SKIP_CREATE_DATABASE=true`，且控制台已存在 `health_archive` 库。

### 七、启动后端与前端

```bash
cd backend
python -m venv venv
# Windows: venv\Scripts\activate
# Mac/Linux: source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

成功标志：

```
INFO:     Uvicorn running on http://127.0.0.1:8000
INFO:     Application startup complete.
```

健康检查：http://127.0.0.1:8000/api/health

**新开终端**启动前端：

```bash
cd frontend
npm install
npm run dev
```

访问 **http://localhost:5173**

### 八、TDSQL 常见问题

| 现象 | 处理 |
|------|------|
| `Access denied for user 'health_user'` | 控制台若无该账号，请改用 **`root`** 或先创建对应账号 |
| `ERROR 1227 ... SQL_LOG_BIN` | 云库禁止该语句，请使用仓库内已修复的 `database/dump.sql` 重新导入 |
| 连接超时 | 检查外网是否开启、安全组端口、主机与端口是否为 **外网** 配置 |
| `1045` 密码错误 | 在「账号管理」重置密码，注意 `-p` 与密码之间无空格：`-p你的密码` |
| 端口连不上 | 外网端口多为 `22521` 等，**不要**误用内网 `3306` 连本机 |

---

## 本地 MySQL 开发（可选）

若仅在本地调试、不使用腾讯云，可按以下步骤：

### 1. 安装并启动 MySQL

确保 MySQL 服务已运行（Windows 可在「服务」中启动 MySQL）。

### 2. 配置 `backend/.env`

```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=你的本地MySQL密码
DB_NAME=health_archive
```

### 3. 导入数据库

```bash
mysql -u root -p -e "CREATE DATABASE IF NOT EXISTS health_archive DEFAULT CHARACTER SET utf8mb4"
mysql -u root -p health_archive < database/dump.sql
```

Windows PowerShell：

```powershell
mysql -u root -p -e "CREATE DATABASE IF NOT EXISTS health_archive DEFAULT CHARACTER SET utf8mb4"
cmd /c "mysql -u root -p health_archive < database\dump.sql"
```

### 4. 启动服务

与上文「启动后端与前端」相同。

---

## 预设账号

| 角色 | 用户名 | 密码 |
|------|--------|------|
| 管理员 | admin | admin123 |
| 普通用户 | demo | demo123 |

## 项目结构

```
health-archive-main/
├── database/
│   ├── dump.sql              # 演示数据（兼容 TDSQL-C 导入）
│   └── init.sql              # 建表 SQL（参考用）
├── backend/
│   ├── .env.example          # 环境变量模板（含 TDSQL 说明）
│   ├── requirements.txt
│   └── app/
│       ├── main.py
│       ├── config.py           # 数据库连接（支持 SSL、跳过建库）
│       ├── database.py
│       ├── models.py
│       ├── init_data.py
│       └── routers/
└── frontend/
    ├── vite.config.js          # /api 代理到 localhost:8000
    └── src/
```

## 数据库表设计

| 表名 | 说明 |
|------|------|
| users | 用户表（含管理员） |
| family_relations | 亲属绑定关系 |
| institutions | 体检机构 |
| checkup_categories | 体检项目分类 |
| checkup_items | 体检项目（含参考范围） |
| checkup_reports | 体检报告 |
| checkup_results | 体检结果（具体指标值） |

## 技术栈

- **前端**: Vue 3 + Element Plus + ECharts + Axios + Vue Router + Pinia
- **后端**: Python FastAPI + SQLAlchemy + PyMySQL
- **数据库**: 腾讯云 **TDSQL-C MySQL 版**（MySQL 8.0 兼容）；本地可用 MySQL
- **认证**: JWT Token

## 常见问题

### pip install 报错

确保 Python 3.9+，并升级 pip：`pip install --upgrade pip`

Windows 若找不到 `python`，可使用：

`C:\Users\<用户名>\AppData\Local\Python\bin\python.exe`

### 数据库连接失败

1. **TDSQL**：确认 `.env` 为外网主机、外网端口，`DB_SKIP_CREATE_DATABASE=true`，安全组已放行
2. **本地 MySQL**：确认服务已启动，端口为 `3306`
3. 检查 `backend/.env` 中用户名、密码、库名 `health_archive`

### 前端页面白屏或接口失败

1. 确认后端已启动（http://127.0.0.1:8000/api/health 返回 ok）
2. 确认前端已启动（http://localhost:5173）
3. 查看浏览器控制台 Network 面板

### npm install 报错

`npm cache clean --force` 后重新 `npm install`
