-- Amazon Rides Database Schema

-- Drop existing tables if they exist
DROP TABLE IF EXISTS rides CASCADE;
DROP TABLE IF EXISTS drivers CASCADE;
DROP TABLE IF EXISTS users CASCADE;

CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    user_id VARCHAR(10) UNIQUE NOT NULL,
    name VARCHAR(100) DEFAULT 'User'
);

CREATE TABLE drivers (
    id SERIAL PRIMARY KEY,
    driver_id VARCHAR(10) UNIQUE NOT NULL,
    name VARCHAR(100) DEFAULT 'Driver',
    available BOOLEAN DEFAULT TRUE,
    assigned_user_id VARCHAR(10) NULL
);

CREATE TABLE rides (
    id SERIAL PRIMARY KEY,
    user_id VARCHAR(10) NOT NULL,
    driver_id VARCHAR(10) NULL,
    status VARCHAR(20) DEFAULT 'pending',  -- pending, accepted, reached, completed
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

-- Insert sample users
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

-- Insert sample drivers
INSERT INTO drivers (driver_id, name) VALUES 
    ('d1', 'Driver 1'), 
    ('d2', 'Driver 2'), 
    ('d3', 'Driver 3'), 
    ('d4', 'Driver 4'), 
    ('d5', 'Driver 5');
