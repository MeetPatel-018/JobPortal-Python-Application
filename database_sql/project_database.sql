-- Job Portal Database Setup
-- This file creates the complete database structure for the Job Portal application

-- Create Database
CREATE DATABASE IF NOT EXISTS job_portal;
USE job_portal;

-- Drop existing tables to ensure clean setup
DROP TABLE IF EXISTS applications;
DROP TABLE IF EXISTS resume;
DROP TABLE IF EXISTS company;
DROP TABLE IF EXISTS user;

-- Create user table for job seekers
CREATE TABLE user (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    mobile_no VARCHAR(10) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create company table for job postings
CREATE TABLE company (
    C_id INT AUTO_INCREMENT PRIMARY KEY,
    c_name VARCHAR(100) NOT NULL,
    post VARCHAR(100) NOT NULL,
    location VARCHAR(100) NOT NULL,
    salary DECIMAL(10,2) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create resume table for job seeker profiles
CREATE TABLE resume (
    R_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    mobile_no VARCHAR(10) NOT NULL,
    age INT NOT NULL,
    degree VARCHAR(100) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (email) REFERENCES user(email) ON DELETE CASCADE
);

-- Create applications table to track job applications
CREATE TABLE applications (
    A_id INT AUTO_INCREMENT PRIMARY KEY,
    c_id INT NOT NULL,
    c_name VARCHAR(100) NOT NULL,
    seeker_email VARCHAR(100) NOT NULL,
    application_date DATE NOT NULL,
    status VARCHAR(50) DEFAULT 'Pending',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (c_id) REFERENCES company(C_id) ON DELETE CASCADE,
    FOREIGN KEY (seeker_email) REFERENCES user(email) ON DELETE CASCADE
);

-- Insert sample data for testing

-- Insert sample job seekers
INSERT INTO user (name, email, password, mobile_no) VALUES
('John Doe', 'john.doe@email.com', 'password123', '9876543210'),
('Jane Smith', 'jane.smith@email.com', 'password456', '9876543211'),
('Mike Johnson', 'mike.johnson@email.com', 'password789', '9876543212');

-- Insert sample job postings
INSERT INTO company (c_name, post, location, salary) VALUES
('Tech Solutions Inc.', 'Software Developer', 'New York', 75000.00),
('Digital Innovations', 'Data Analyst', 'San Francisco', 85000.00),
('Cloud Systems', 'DevOps Engineer', 'Seattle', 90000.00),
('Mobile Apps Co', 'Mobile Developer', 'Austin', 80000.00),
('AI Technologies', 'Machine Learning Engineer', 'Boston', 95000.00);

-- Insert sample resumes
INSERT INTO resume (name, email, mobile_no, age, degree) VALUES
('John Doe', 'john.doe@email.com', '9876543210', 28, 'Bachelor of Computer Science'),
('Jane Smith', 'jane.smith@email.com', '9876543211', 26, 'Master of Data Science'),
('Mike Johnson', 'mike.johnson@email.com', '9876543212', 30, 'Bachelor of Software Engineering');

-- Insert sample applications
INSERT INTO applications (c_id, c_name, seeker_email, application_date) VALUES
(1, 'Tech Solutions Inc.', 'john.doe@email.com', '2024-01-15'),
(2, 'Digital Innovations', 'jane.smith@email.com', '2024-01-16'),
(3, 'Cloud Systems', 'mike.johnson@email.com', '2024-01-17');

-- Create indexes for better performance
CREATE INDEX idx_user_email ON user(email);
CREATE INDEX idx_company_location ON company(location);
CREATE INDEX idx_company_post ON company(post);
CREATE INDEX idx_applications_seeker ON applications(seeker_email);
CREATE INDEX idx_applications_company ON applications(c_id);

-- Create view for job applications with details
CREATE VIEW application_details AS
SELECT 
    a.A_id,
    a.c_id,
    c.c_name,
    c.post,
    c.location,
    c.salary,
    u.name as seeker_name,
    u.email as seeker_email,
    a.application_date,
    a.status
FROM applications a
JOIN company c ON a.c_id = c.C_id
JOIN user u ON a.seeker_email = u.email;

-- Create stored procedure for getting jobs by location
DELIMITER //
CREATE PROCEDURE GetJobsByLocation(IN location_param VARCHAR(100))
BEGIN
    SELECT * FROM company WHERE location = location_param;
END //
DELIMITER ;

-- Create stored procedure for getting jobs by post
DELIMITER //
CREATE PROCEDURE GetJobsByPost(IN post_param VARCHAR(100))
BEGIN
    SELECT * FROM company WHERE post = post_param;
END //
DELIMITER ;

-- Create trigger to update application status (example)
DELIMITER //
CREATE TRIGGER before_application_insert
BEFORE INSERT ON applications
FOR EACH ROW
BEGIN
    IF NEW.status IS NULL THEN
        SET NEW.status = 'Pending';
    END IF;
END //
DELIMITER ;

-- Display success message
SELECT 'Job Portal Database setup completed successfully!' as message;
SELECT COUNT(*) as total_users FROM user;
SELECT COUNT(*) as total_companies FROM company;
SELECT COUNT(*) as total_resumes FROM resume;
SELECT COUNT(*) as total_applications FROM applications;
