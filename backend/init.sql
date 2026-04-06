-- ============================================================
-- 花语轩鲜花商城 - MySQL 初始化脚本
-- ============================================================
SET NAMES utf8mb4;

CREATE DATABASE IF NOT EXISTS flower_shop DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE flower_shop;

-- -----------------------------------------------------------
-- 用户表
-- -----------------------------------------------------------
CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL,
    nickname VARCHAR(100) DEFAULT '',
    phone VARCHAR(20) DEFAULT '',
    avatar VARCHAR(500) DEFAULT '',
    is_active TINYINT(1) NOT NULL DEFAULT 1,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_username (username)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- -----------------------------------------------------------
-- 鲜花表
-- -----------------------------------------------------------
CREATE TABLE IF NOT EXISTS flowers (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    price DOUBLE NOT NULL,
    original_price DOUBLE DEFAULT NULL,
    category VARCHAR(50) NOT NULL,
    image VARCHAR(500) DEFAULT '',
    images TEXT DEFAULT NULL,
    description TEXT DEFAULT NULL,
    detail TEXT DEFAULT NULL,
    stock INT NOT NULL DEFAULT 0,
    sales INT NOT NULL DEFAULT 0,
    is_hot TINYINT(1) NOT NULL DEFAULT 0,
    is_new TINYINT(1) NOT NULL DEFAULT 0,
    is_recommend TINYINT(1) NOT NULL DEFAULT 0,
    status INT NOT NULL DEFAULT 1,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_name (name),
    INDEX idx_category (category)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- -----------------------------------------------------------
-- 购物车表
-- -----------------------------------------------------------
CREATE TABLE IF NOT EXISTS cart_items (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    flower_id INT NOT NULL,
    quantity INT NOT NULL DEFAULT 1,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_user_id (user_id),
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (flower_id) REFERENCES flowers(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- -----------------------------------------------------------
-- 订单表
-- -----------------------------------------------------------
CREATE TABLE IF NOT EXISTS orders (
    id INT AUTO_INCREMENT PRIMARY KEY,
    order_no VARCHAR(50) NOT NULL UNIQUE,
    user_id INT NOT NULL,
    total_amount DOUBLE NOT NULL DEFAULT 0,
    status INT NOT NULL DEFAULT 0 COMMENT '0=待付款,1=已付款,2=已发货,3=已完成,4=已取消',
    receiver_name VARCHAR(100) NOT NULL,
    receiver_phone VARCHAR(20) NOT NULL,
    receiver_address VARCHAR(500) NOT NULL,
    remark TEXT DEFAULT NULL,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_order_no (order_no),
    INDEX idx_user_id (user_id),
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- -----------------------------------------------------------
-- 订单详情表
-- -----------------------------------------------------------
CREATE TABLE IF NOT EXISTS order_items (
    id INT AUTO_INCREMENT PRIMARY KEY,
    order_id INT NOT NULL,
    flower_id INT NOT NULL,
    flower_name VARCHAR(100) NOT NULL,
    flower_image VARCHAR(500) DEFAULT '',
    price DOUBLE NOT NULL,
    quantity INT NOT NULL DEFAULT 1,
    subtotal DOUBLE NOT NULL DEFAULT 0,
    INDEX idx_order_id (order_id),
    FOREIGN KEY (order_id) REFERENCES orders(id) ON DELETE CASCADE,
    FOREIGN KEY (flower_id) REFERENCES flowers(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ============================================================
-- 插入测试用户 (bcrypt 加密)
-- 用户名 admin 密码 admin123 / 用户名 user 密码 user123
-- ============================================================
INSERT INTO users (username, password, nickname, phone, avatar) VALUES
('admin', '$2b$12$BNa/xr0PKRzCWyNNTcUDSe1u.otJE.TYR/rmoJqxnU3KADSJy0v0i', '管理员', '13800000001', ''),
('user', '$2b$12$bLlJxn47a6kaVlEmTDjOzu3XSmw0.LFE1taGZ0RT4RM95O/8OcJM2', '普通用户', '13800000002', '');

-- ============================================================
-- 插入 10 朵鲜花数据
-- ============================================================
INSERT INTO flowers (name, price, original_price, category, image, images, description, detail, stock, sales, is_hot, is_new, is_recommend, status) VALUES
(
    '红玫瑰',
    39.9,
    59.9,
    '玫瑰',
    'https://picsum.photos/seed/rose/400/400',
    '["https://picsum.photos/seed/rose1/400/400","https://picsum.photos/seed/rose2/400/400","https://picsum.photos/seed/rose3/400/400"]',
    '经典红玫瑰花束，代表热烈的爱情与浪漫，是表达爱意的最佳选择。',
    '精选A级红玫瑰11枝，搭配满天星、尤加利叶，韩式花束包装。花材新鲜，当日采摘，保证花期持久。',
    200, 156, 1, 0, 1, 1
),
(
    '白百合',
    49.9,
    79.9,
    '百合',
    'https://picsum.photos/seed/lily/400/400',
    '["https://picsum.photos/seed/lily1/400/400","https://picsum.photos/seed/lily2/400/400","https://picsum.photos/seed/lily3/400/400"]',
    '纯白百合花束，象征纯洁与高雅，适合送给挚爱的亲人或朋友。',
    '精选多头白百合5枝，搭配绿叶，简约优雅包装。花香馥郁，适合居家装饰或送礼。',
    150, 98, 1, 0, 1, 1
),
(
    '向日葵',
    29.9,
    45.9,
    '向日葵',
    'https://picsum.photos/seed/sunflower/400/400',
    '["https://picsum.photos/seed/sunflower1/400/400","https://picsum.photos/seed/sunflower2/400/400","https://picsum.photos/seed/sunflower3/400/400"]',
    '阳光向日葵花束，代表积极向上与希望，送去温暖和正能量。',
    '精选大朵向日葵6枝，搭配尤加利叶、小雏菊，阳光主题包装。适合毕业典礼、开业庆典、探望病人。',
    180, 67, 0, 1, 1, 1
),
(
    '粉色康乃馨',
    35.9,
    55.9,
    '康乃馨',
    'https://picsum.photos/seed/carnation/400/400',
    '["https://picsum.photos/seed/carnation1/400/400","https://picsum.photos/seed/carnation2/400/400","https://picsum.photos/seed/carnation3/400/400"]',
    '粉色康乃馨花束，代表感恩与温暖，是母亲节、教师节的经典之选。',
    '精选粉色康乃馨19枝，搭配石竹梅、银叶菊，温馨粉色系包装。花语：感恩、温暖、祝福。',
    120, 203, 1, 0, 1, 1
),
(
    '薰衣草花束',
    45.9,
    69.9,
    '薰衣草',
    'https://picsum.photos/seed/lavender/400/400',
    '["https://picsum.photos/seed/lavender1/400/400","https://picsum.photos/seed/lavender2/400/400","https://picsum.photos/seed/lavender3/400/400"]',
    '浪漫薰衣草干花束，淡雅紫色带来宁静与浪漫的氛围。',
    '天然薰衣草干花一大束，搭配满天星干花，自然风干保持香气。可长期保存，适合家居装饰、送礼。',
    100, 45, 0, 1, 0, 1
),
(
    '蓝色绣球花',
    59.9,
    89.9,
    '绣球花',
    'https://picsum.photos/seed/hydrangea/400/400',
    '["https://picsum.photos/seed/hydrangea1/400/400","https://picsum.photos/seed/hydrangea2/400/400","https://picsum.photos/seed/hydrangea3/400/400"]',
    '梦幻蓝色绣球花束，花团锦簇，象征团聚与美满。',
    '精选进口蓝色绣球花3枝，搭配尤加利叶、洋桔梗，高级蓝色系包装。花朵饱满，色彩梦幻。',
    80, 32, 0, 1, 1, 1
),
(
    '郁金香',
    42.9,
    65.9,
    '郁金香',
    'https://picsum.photos/seed/tulip/400/400',
    '["https://picsum.photos/seed/tulip1/400/400","https://picsum.photos/seed/tulip2/400/400","https://picsum.photos/seed/tulip3/400/400"]',
    '优雅郁金香花束，荷兰经典花卉，代表优雅与永恒的爱。',
    '精选荷兰进口郁金香10枝（混色），搭配绿叶，简约欧式包装。郁金香花语：永恒的爱、优雅、高贵。',
    160, 87, 1, 0, 1, 1
),
(
    '满天星',
    25.9,
    39.9,
    '满天星',
    'https://picsum.photos/seed/babysbreath/400/400',
    '["https://picsum.photos/seed/babysbreath1/400/400","https://picsum.photos/seed/babysbreath2/400/400","https://picsum.photos/seed/babysbreath3/400/400"]',
    '梦幻满天星花束，如繁星点点，清新淡雅的浪漫之选。',
    '精选白色满天星一大扎，蓬松饱满，可鲜花也可自然风干。适合送闺蜜、表白、装饰。',
    300, 178, 0, 0, 1, 1
),
(
    '牡丹',
    69.9,
    99.9,
    '牡丹',
    'https://picsum.photos/seed/peony/400/400',
    '["https://picsum.photos/seed/peony1/400/400","https://picsum.photos/seed/peony2/400/400","https://picsum.photos/seed/peony3/400/400"]',
    '国色天香牡丹花束，花中之王，雍容华贵，象征富贵吉祥。',
    '精选粉色牡丹5枝，搭配尤加利叶，高档礼盒包装。牡丹花期珍贵，数量有限，先到先得。',
    60, 28, 1, 0, 1, 1
),
(
    '雏菊',
    22.9,
    35.9,
    '雏菊',
    'https://picsum.photos/seed/daisy/400/400',
    '["https://picsum.photos/seed/daisy1/400/400","https://picsum.photos/seed/daisy2/400/400","https://picsum.photos/seed/daisy3/400/400"]',
    '清新小雏菊花束，代表天真、纯洁与快乐，日常送花的最佳选择。',
    '精选小雏菊一大扎（约20枝），搭配情人草，清新自然包装。价格亲民，适合日常装饰、送礼。',
    250, 134, 0, 1, 1, 1
);
