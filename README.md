# 花语轩鲜花商城

## 1. How to Run

### Docker 方式（推荐）

```bash
docker compose up --build -d
```

启动后访问：
- 前端：http://localhost:8081
- 后端 API：http://localhost:8080

停止服务：

```bash
docker compose down
```

### 手动方式

**1. 启动 MySQL 8.0**

创建数据库 `flower_shop`，导入初始数据：

```bash
mysql -u root -p flower_shop < backend/init.sql
```

**2. 启动后端**

```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --host 0.0.0.0 --port 8080
```

**3. 启动前端**

```bash
# 用户前台
cd frontend-user
npm install
npm run dev -- --port 8081

# 管理后台（另开终端）
cd frontend-admin
npm install
npm run dev -- --port 3001
```

## 2. Services

| 服务         | 地址                    | 说明                 |
| ------------ | ----------------------- | -------------------- |
| Frontend     | http://localhost:8081   | Vue 3 用户前台       |
| Frontend Admin | http://localhost:8082 | Vue 3 管理后台       |
| Backend      | http://localhost:8080   | FastAPI 后端         |
| MySQL        | localhost:3306          | MySQL 8.0 数据库     |

## 3. 测试账号

| 角色   | 用户名 | 密码      |
| ------ | ------ | --------- |
| 管理员 | admin  | admin123  |
| 普通用户 | user | user123   |

## 4. 题目内容

> 给我写一个简单的vue鲜花商城项目要求以下功能:注册登录、首页、搜索、详情页、购物车页、分页、结算、退出登陆。有结算之后的订单页，鲜花要有十种

## 5. 项目结构

```
label-02264/
├── docker-compose.yml
├── README.md
├── backend/
│   ├── Dockerfile
│   ├── requirements.txt
│   ├── init.sql
│   └── app/
│       ├── main.py
│       ├── core/
│       │   ├── config.py
│       │   ├── database.py
│       │   ├── deps.py
│       │   └── security.py
│       ├── models/
│       │   ├── user.py
│       │   ├── flower.py
│       │   ├── cart.py
│       │   └── order.py
│       ├── routers/
│       │   ├── auth.py
│       │   ├── flower.py
│       │   ├── cart.py
│       │   └── order.py
│       ├── schemas/
│       │   ├── user.py
│       │   ├── flower.py
│       │   ├── cart.py
│       │   └── order.py
│       └── services/
│           ├── user_service.py
│           ├── flower_service.py
│           ├── cart_service.py
│           └── order_service.py
├── frontend-user/
│   ├── Dockerfile
│   ├── nginx.conf
│   ├── package.json
│   ├── vite.config.js
│   ├── index.html
│   └── src/
│       ├── main.js
│       ├── App.vue
│       ├── api/
│       │   ├── index.js
│       │   ├── auth.js
│       │   ├── flower.js
│       │   ├── cart.js
│       │   └── order.js
│       ├── composables/
│       │   └── useAuth.js
│       ├── router/
│       │   └── index.js
│       ├── stores/
│       │   ├── user.js
│       │   └── cart.js
│       ├── styles/
│       │   ├── global.css
│       │   └── tokens.css
│       └── utils/
│           └── index.js
├── frontend-admin/
│   ├── Dockerfile
│   ├── nginx.conf
│   ├── package.json
│   ├── vite.config.js
│   ├── index.html
│   └── src/
│       ├── main.js
│       ├── App.vue
│       ├── api/
│       │   ├── index.js
│       │   ├── auth.js
│       │   └── admin.js
│       ├── layouts/
│       │   └── AdminLayout.vue
│       ├── router/
│       │   └── index.js
│       ├── stores/
│       │   └── user.js
│       ├── styles/
│       │   └── global.css
│       └── views/
│           ├── LoginView.vue
│           ├── OrderListView.vue
│           └── FlowerListView.vue
└── docs/
    └── project_design.md
```

## 6. 功能清单

| 功能       | 说明                                         |
| ---------- | -------------------------------------------- |
| 注册登录   | 用户注册与登录，JWT Token 鉴权               |
| 首页       | 鲜花列表展示，支持分页浏览                   |
| 搜索       | 按鲜花名称关键词搜索                         |
| 详情页     | 鲜花详细信息展示，可加入购物车               |
| 购物车页   | 查看购物车商品，修改数量，删除商品           |
| 分页       | 商品列表分页加载                             |
| 结算       | 购物车商品结算，生成订单                     |
| 支付       | 订单提交后进入收银台完成支付，管理员在后台发货，用户确认收货完成订单闭环 |
| 管理后台   | 管理员登录后可进行订单发货、商品上架/下架等操作                         |
| 订单页     | 查看结算后的订单列表及订单详情               |
| 退出登录   | 清除登录状态，返回登录页                     |
| 十种鲜花   | 系统预置十种鲜花数据                         |
