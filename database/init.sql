CREATE DATABASE IF NOT EXISTS health_archive DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE health_archive;

CREATE TABLE IF NOT EXISTS users (
    id INT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(50) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    real_name VARCHAR(50),
    gender ENUM('male', 'female') DEFAULT 'male',
    birth_date DATE,
    phone VARCHAR(20),
    id_card VARCHAR(18),
    role ENUM('user', 'admin') DEFAULT 'user',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS family_relations (
    id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT NOT NULL,
    relative_id INT NOT NULL,
    relation_type VARCHAR(20) NOT NULL,
    status ENUM('pending', 'accepted', 'rejected') DEFAULT 'pending',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (relative_id) REFERENCES users(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS institutions (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    address VARCHAR(255),
    phone VARCHAR(20),
    district VARCHAR(50),
    type ENUM('public', 'private') DEFAULT 'public',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS checkup_categories (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(50) NOT NULL,
    sort_order INT DEFAULT 0
);

CREATE TABLE IF NOT EXISTS checkup_items (
    id INT PRIMARY KEY AUTO_INCREMENT,
    category_id INT NOT NULL,
    name VARCHAR(100) NOT NULL,
    unit VARCHAR(20),
    reference_low DOUBLE,
    reference_high DOUBLE,
    description TEXT,
    item_type ENUM('quantitative', 'qualitative') DEFAULT 'quantitative',
    FOREIGN KEY (category_id) REFERENCES checkup_categories(id)
);

CREATE TABLE IF NOT EXISTS checkup_reports (
    id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT NOT NULL,
    institution_id INT,
    checkup_date DATE NOT NULL,
    package_name VARCHAR(50),
    notes TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (institution_id) REFERENCES institutions(id) ON SET NULL
);

CREATE TABLE IF NOT EXISTS checkup_results (
    id INT PRIMARY KEY AUTO_INCREMENT,
    report_id INT NOT NULL,
    item_id INT NOT NULL,
    value_numeric DOUBLE,
    value_text VARCHAR(255),
    is_abnormal TINYINT DEFAULT 0,
    FOREIGN KEY (report_id) REFERENCES checkup_reports(id) ON DELETE CASCADE,
    FOREIGN KEY (item_id) REFERENCES checkup_items(id)
);
