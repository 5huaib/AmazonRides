-- Run this script to reset and initialize the database
-- Execute with: psql -U amazon_user -d amazon_rides -f reset_db.sql
-- Or from psql prompt: \i reset_db.sql

-- Drop existing tables if they exist
DROP TABLE IF EXISTS rides CASCADE;
DROP TABLE IF EXISTS drivers CASCADE;
DROP TABLE IF EXISTS users CASCADE;

-- Create users table
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    user_id VARCHAR(10) UNIQUE NOT NULL,
    name VARCHAR(100) DEFAULT 'User'
);

-- Create drivers table
CREATE TABLE drivers (
    id SERIAL PRIMARY KEY,
    driver_id VARCHAR(10) UNIQUE NOT NULL,
    name VARCHAR(100) DEFAULT 'Driver',
    available BOOLEAN DEFAULT TRUE,
    assigned_user_id VARCHAR(10) NULL
);

-- Create rides table
CREATE TABLE rides (
    id SERIAL PRIMARY KEY,
    user_id VARCHAR(10) NOT NULL,
    driver_id VARCHAR(10) NULL,
    status VARCHAR(20) DEFAULT 'pending',
    source VARCHAR(100),
    destination VARCHAR(100),
    source_lat DECIMAL(10, 8),
    source_lng DECIMAL(11, 8),
    dest_lat DECIMAL(10, 8),
    dest_lng DECIMAL(11, 8),
    contact_no VARCHAR(15),
    otp VARCHAR(6),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id),
    FOREIGN KEY (driver_id) REFERENCES drivers(driver_id)
);

-- Insert sample users (u1 to u10)
INSERT INTO users (user_id, name) VALUES 
    ('u1', 'User 1'), 
    ('u2', 'User 2'), 
    ('u3', 'User 3'), 
    ('u4', 'User 4'), 
    ('u5', 'User 5'),
    ('u6', 'User 6'),
    ('u7', 'User 7'),
    ('u8', 'User 8'),
    ('u9', 'User 9'),
    ('u10', 'User 10');

-- Insert sample drivers (d1 to d5)
INSERT INTO drivers (driver_id, name) VALUES 
    ('d1', 'Driver 1'), 
    ('d2', 'Driver 2'), 
    ('d3', 'Driver 3'), 
    ('d4', 'Driver 4'), 
    ('d5', 'Driver 5');

-- Display confirmation
SELECT 'Users table created with ' || COUNT(*) || ' users' FROM users;
SELECT 'Drivers table created with ' || COUNT(*) || ' drivers' FROM drivers;
SELECT 'Database initialization complete!' AS status;
