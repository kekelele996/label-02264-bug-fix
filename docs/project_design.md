# 项目设计文档 - 花语轩鲜花商城

## 1. 系统架构

```mermaid
flowchart TD
    subgraph 用户端["用户端 (Vue 3 + Element Plus)"]
        A[登录/注册] --> B[首页]
        B --> C[搜索]
        B --> D[商品详情]
        D --> E[购物车]
        E --> F[结算]
        F --> G[订单列表]
    end

    subgraph 后端["后端 (FastAPI)"]
        H[Auth Router]
        I[Flower Router]
        J[Cart Router]
        K[Order Router]
    end

    subgraph 数据库["MySQL 8.0"]
        L[(users)]
        M[(flowers)]
        N[(cart_items)]
        O[(orders)]
        P[(order_items)]
    end

    用户端 -->|HTTP/REST| 后端
    后端 -->|SQLAlchemy ORM| 数据库
```

## 2. 数据模型

```mermaid
erDiagram
    users {
        int id PK
        varchar username UK
        varchar password_hash
        varchar nickname
        varchar phone
        varchar avatar
        datetime created_at
        datetime updated_at
    }

    flowers {
        int id PK
        varchar name
        varchar category
        decimal price
        decimal original_price
        varchar image_url
        text description
        int stock
        int sales
        boolean is_hot
        boolean is_new
        datetime created_at
    }

    cart_items {
        int id PK
        int user_id FK
        int flower_id FK
        int quantity
        datetime created_at
        datetime updated_at
    }

    orders {
        int id PK
        varchar order_no UK
        int user_id FK
        decimal total_amount
        varchar status
        varchar receiver_name
        varchar receiver_phone
        varchar receiver_address
        text remark
        datetime created_at
        datetime updated_at
    }

    order_items {
        int id PK
        int order_id FK
        int flower_id FK
        varchar flower_name
        varchar flower_image
        decimal price
        int quantity
        decimal subtotal
    }

    users ||--o{ cart_items : "拥有"
    flowers ||--o{ cart_items : "被加入"
    users ||--o{ orders : "下单"
    orders ||--|{ order_items : "包含"
    flowers ||--o{ order_items : "被购买"
```

## 3. 接口清单

### Auth 模块
- [POST] /api/auth/register - 用户注册
- [POST] /api/auth/login - 用户登录
- [GET] /api/auth/profile - 获取当前用户信息
- [PUT] /api/auth/profile - 更新用户信息

### Flower 模块
- [GET] /api/flowers - 获取鲜花列表（支持分页、搜索、分类筛选）
- [GET] /api/flowers/:id - 获取鲜花详情
- [GET] /api/flowers/categories - 获取所有分类
- [GET] /api/flowers/hot - 获取热门鲜花
- [GET] /api/flowers/new - 获取新品鲜花

### Cart 模块
- [GET] /api/cart - 获取购物车列表
- [POST] /api/cart - 添加商品到购物车
- [PUT] /api/cart/:id - 更新购物车商品数量
- [DELETE] /api/cart/:id - 删除购物车商品
- [DELETE] /api/cart - 清空购物车

### Order 模块
- [POST] /api/orders - 创建订单（结算）
- [GET] /api/orders - 获取订单列表（支持分页）
- [GET] /api/orders/:id - 获取订单详情
- [PUT] /api/orders/:id/cancel - 取消订单

## 4. 页面清单

| 页面 | 路由 | 功能描述 |
|------|------|---------|
| 登录页 | /login | 用户登录，支持账号密码登录 |
| 注册页 | /register | 新用户注册，包含表单校验 |
| 首页 | / | 展示热门鲜花、新品推荐、分类入口 |
| 搜索页 | /search | 关键词搜索、分类筛选、价格排序 |
| 商品详情 | /flower/:id | 鲜花详细信息、加入购物车 |
| 购物车 | /cart | 购物车列表、数量修改、删除、小计 |
| 结算页 | /checkout | 填写收货信息、确认订单、提交 |
| 订单列表 | /orders | 查看历史订单、订单状态 |
| 订单详情 | /orders/:id | 查看订单详细信息 |

## 5. 前端设计规范

### 5.1 设计方向
- 美学风格：**自然有机 × 浪漫花艺** — 温暖的大地色调配花卉元素，营造优雅温馨的购物体验
- 设计关键词：浪漫、自然、温馨、优雅、生机
- 情绪参考：阳光午后的花店，空气中弥漫着花香，柔和的光线透过落地窗

### 5.2 色彩体系
- **主色 (Primary)**：`#D4726A` (Dusty Rose) — 导航栏、主要按钮、品牌标识
- **辅色 (Secondary)**：`#5B8C5A` (Sage Green) — 标签、辅助按钮、成功状态
- **强调色 (Accent)**：`#E8A87C` (Warm Peach) — 价格高亮、促销标签、重点信息
- **中性色阶梯**：
  - 50: `#FAFAF9` / 100: `#F5F5F4` / 200: `#E7E5E4` / 300: `#D6D3D1`
  - 400: `#A8A29E` / 500: `#78716C` / 600: `#57534E`
  - 700: `#44403C` / 800: `#292524` / 900: `#1C1917` / 950: `#0C0A09`
- **语义色**：
  - Success: `#5B8C5A` / Warning: `#E8A87C` / Error: `#DC4446` / Info: `#6B8EB5`
- **60-30-10 分配**：60% 暖白背景 / 30% 灰绿辅色 / 10% 玫瑰强调色

### 5.3 字体体系
- **标题字体**：`"Playfair Display", "Noto Serif SC", serif` — Google Fonts 引入
- **正文字体**：`"Noto Sans SC", "Source Han Sans SC", sans-serif` — Google Fonts 引入
- **字号阶梯**：xs(12px) / sm(14px) / base(16px) / lg(18px) / xl(20px) / 2xl(24px) / 3xl(30px) / 4xl(36px)
- **行高**：正文 1.6 / 标题 1.2~1.3
- **字重**：Regular(400) / Medium(500) / Semibold(600) / Bold(700)

### 5.4 间距与布局
- **基准单位**：4px
- **间距阶梯**：4 / 8 / 12 / 16 / 24 / 32 / 48 / 64
- **最大内容宽度**：1200px，居中显示
- **栅格**：基于 CSS Grid/Flex，商品卡片采用响应式网格
- **响应式断点**：sm(640px) / md(768px) / lg(1024px) / xl(1280px)

### 5.5 组件规范
- **圆角**：sm(4px) / md(8px) / lg(12px) / xl(16px) / full(999px)
- **阴影层级**：
  - sm: `0 1px 2px rgba(0,0,0,0.05)`
  - md: `0 4px 6px -1px rgba(0,0,0,0.07)`
  - lg: `0 10px 15px -3px rgba(0,0,0,0.08)`
  - xl: `0 20px 25px -5px rgba(0,0,0,0.1)`
- **卡片样式**：白色背景、md 圆角、sm 阴影、hover 时提升至 lg 阴影 + 微位移

### 5.6 动效规范
- **过渡时长**：快(150ms) / 中(300ms) / 慢(450ms)
- **缓动函数**：`cubic-bezier(0.4, 0, 0.2, 1)` (ease-out)
- **三层动效**：
  - 页面级：路由切换 fade + translateY 过渡
  - 区块级：卡片 staggered 入场、列表交错出现
  - 元素级：按钮 hover 缩放、输入框 focus 高亮、图片 hover 放大

### 5.7 平台适配说明
- 目标平台：Web 浏览器
- 自适应布局：支持桌面端（1200px+）和平板（768px+）
- 鼠标 hover 交互 + 键盘导航支持
