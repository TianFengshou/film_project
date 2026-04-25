# 影游公司综合业务平台 (Film & Game Company Integrated Platform)

## 项目概述 (Project Overview)

本项目是一个面向影游公司的综合业务管理平台，涵盖影视项目管理、游戏项目管理、用户会员体系、数据分析以及营销推广等核心业务模块。

This project is an integrated business management platform for a film and gaming company, covering core modules including film project management, game project management, user membership system, data analytics, and marketing & promotion.

---

## 技术栈 (Tech Stack)

| 层次 | 技术 |
|------|------|
| 后端框架 | Python 3.11 / Django 4.2 / Django REST Framework |
| 数据库 | PostgreSQL 15（主库） / Redis 7（缓存 & 消息队列） |
| 任务队列 | Celery 5 |
| 搜索引擎 | Elasticsearch 8 |
| 对象存储 | AWS S3 / 阿里云 OSS |
| 容器化 | Docker / Docker Compose |
| CI/CD | GitHub Actions |
| 前端（可选扩展） | Vue 3 / TypeScript |

---

## 项目结构 (Project Structure)

```
film_project/
├── config/                     # 项目配置
│   ├── settings/
│   │   ├── base.py             # 基础配置
│   │   ├── development.py      # 开发环境配置
│   │   └── production.py       # 生产环境配置
│   ├── urls.py                 # 根路由
│   └── wsgi.py                 # WSGI 入口
├── apps/
│   ├── films/                  # 影视管理模块
│   ├── games/                  # 游戏管理模块
│   ├── users/                  # 用户 & 会员模块
│   ├── analytics/              # 数据分析模块
│   └── marketing/              # 营销推广模块
├── docs/                       # 项目文档
├── manage.py
└── requirements.txt
```

---

## 核心模块说明 (Core Modules)

### 1. 影视管理模块 (`apps/films`)

负责公司影视项目全生命周期管理：

- **项目立项**：剧本管理、项目审批流程
- **制作管理**：拍摄计划、成本预算、进度跟踪
- **版权管理**：IP 版权登记、授权管理、版税结算
- **发行管理**：院线排片、流媒体发行、海外授权
- **档案归档**：成片资料、宣传物料归档

### 2. 游戏管理模块 (`apps/games`)

覆盖游戏产品从立项到上线的完整流程：

- **项目管理**：研发计划、里程碑管理、版本迭代
- **运营管理**：活动策划、内购配置、数值调优
- **发行平台**：多平台（PC/主机/移动端）发布管理
- **玩家运营**：玩家数据分析、社区管理、客服系统
- **合规审核**：版号申请、内容审核、分级管理

### 3. 用户 & 会员模块 (`apps/users`)

统一的用户身份认证与会员权益体系：

- **账号体系**：注册/登录、OAuth 社交登录、多端同步
- **会员等级**：普通会员、高级会员、VIP 等级权益
- **积分体系**：积分获取规则、积分兑换商城
- **个人中心**：历史记录、收藏、购买记录

### 4. 数据分析模块 (`apps/analytics`)

业务数据的采集、加工与可视化：

- **内容分析**：播放量、评分、用户留存、完播率
- **游戏数据**：DAU/MAU、ARPU、付费转化率、留存率
- **商业报表**：营收看板、成本分析、ROI 分析
- **用户画像**：年龄分布、地域分布、消费偏好

### 5. 营销推广模块 (`apps/marketing`)

整合营销活动管理：

- **活动管理**：营销活动创建、规则配置、效果跟踪
- **优惠券系统**：优惠券生成、核销、防刷机制
- **推送通知**：站内信、短信、App Push、邮件
- **联合推广**：跨影游 IP 联动活动管理

---

## 快速开始 (Quick Start)

### 环境要求

- Python >= 3.11
- PostgreSQL >= 15
- Redis >= 7

### 安装步骤

```bash
# 1. 克隆项目
git clone https://github.com/TianFengshou/film_project.git
cd film_project

# 2. 创建虚拟环境
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 3. 安装依赖
pip install -r requirements.txt

# 4. 配置环境变量
cp .env.example .env
# 编辑 .env 文件，填写数据库、Redis 等配置

# 5. 数据库迁移
python manage.py migrate

# 6. 创建超级用户
python manage.py createsuperuser

# 7. 启动开发服务器
python manage.py runserver
```

### Docker 启动

```bash
docker-compose up -d
```

---

## API 文档 (API Documentation)

启动服务后访问：

- Swagger UI: `http://localhost:8000/api/docs/`
- ReDoc: `http://localhost:8000/api/redoc/`

---

## 开发规范 (Development Standards)

- 遵循 PEP 8 代码风格
- 使用 `black` 格式化代码
- 使用 `flake8` 进行 lint 检查
- 提交前运行 `python manage.py test` 确保测试通过
- 分支命名规范：`feature/xxx`、`bugfix/xxx`、`hotfix/xxx`

---

## 里程碑计划 (Milestone Plan)

| 阶段 | 时间 | 目标 |
|------|------|------|
| Phase 1 | 第 1-2 月 | 用户模块 + 基础影视管理 |
| Phase 2 | 第 3-4 月 | 游戏管理模块 + 数据分析基础功能 |
| Phase 3 | 第 5-6 月 | 营销推广模块 + 高级数据分析 |
| Phase 4 | 第 7-8 月 | 性能优化 + 安全加固 + 上线 |

---

## 许可证 (License)

MIT License
