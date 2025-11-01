CREATE DATABASE IF NOT EXISTS demo_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE demo_db;

CREATE TABLE IF NOT EXISTS items (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    description TEXT NULL
);

INSERT INTO items (name, description)
VALUES
    ('Angular Handbook', 'A starter guide to Angular standalone components.'),
    ('FastAPI Cookbook', 'Favorite async framework tips and tricks.'),
    ('MySQL Essentials', 'Cheat sheet for relational schemas.')
ON DUPLICATE KEY UPDATE name = VALUES(name), description = VALUES(description);

