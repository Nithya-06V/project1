-- Create Database
CREATE DATABASE product_shop;

-- Select Database
USE product_shop;


-- =========================================
-- USERS TABLE
-- =========================================

CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);


-- =========================================
-- PRODUCTS TABLE
-- =========================================

CREATE TABLE products (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(150) NOT NULL,
    price DECIMAL(10,2) NOT NULL,
    image VARCHAR(500),
    description TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);


-- =========================================
-- ORDERS TABLE
-- =========================================

CREATE TABLE orders (
    id INT AUTO_INCREMENT PRIMARY KEY,

    user_id INT NOT NULL,
    product_id INT NOT NULL,

    quantity INT NOT NULL DEFAULT 1,

    total_price DECIMAL(10,2) NOT NULL,

    order_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (user_id)
        REFERENCES users(id)
        ON DELETE CASCADE,

    FOREIGN KEY (product_id)
        REFERENCES products(id)
        ON DELETE CASCADE
);


-- =========================================
-- INSERT SAMPLE USERS
-- =========================================

INSERT INTO users
(name, email, password)
VALUES
('Nithya', 'nithya@gmail.com', '123456'),
('Priya', 'priya@gmail.com', '123456'),
('Kavya', 'kavya@gmail.com', '123456');


-- =========================================
-- INSERT SAMPLE PRODUCTS
-- =========================================

INSERT INTO products
(name, price, image, description)
VALUES

(
    'Wireless Headphones',
    1499.00,
    'https://images.unsplash.com/photo-1505740420928-5e560c06d30e',
    'High quality wireless headphones with clear sound.'
),

(
    'Smart Watch',
    2499.00,
    'https://images.unsplash.com/photo-1523275335684-37898b6baf30',
    'Smart watch with fitness tracking and notifications.'
),

(
    'Laptop',
    54999.00,
    'https://images.unsplash.com/photo-1496181133206-80ce9b88a853',
    'Powerful laptop suitable for students and professionals.'
),

(
    'Smartphone',
    29999.00,
    'https://images.unsplash.com/photo-1511707171634-5f897ff02aa9',
    'Modern smartphone with high quality camera and display.'
),

(
    'Bluetooth Speaker',
    1999.00,
    'https://images.unsplash.com/photo-1608043152269-423dbba4e7e1',
    'Portable Bluetooth speaker with powerful sound.'
),

(
    'Gaming Mouse',
    899.00,
    'https://images.unsplash.com/photo-1527814050087-3793815479db',
    'Ergonomic gaming mouse with accurate tracking.'
);


-- =========================================
-- VIEW USERS
-- =========================================

SELECT * FROM users;


-- =========================================
-- VIEW PRODUCTS
-- =========================================

SELECT * FROM products;


-- =========================================
-- VIEW ORDERS
-- =========================================

SELECT * FROM orders;