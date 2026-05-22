CREATE DATABASE IF NOT EXISTS corp_data_management;
USE corp_data_management;

-- Table 1: The Core Data (Employee Records)
CREATE TABLE IF NOT EXISTS employee_records (
    emp_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(50) NOT NULL,
    department VARCHAR(50) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    salary INT CHECK (salary > 0), -- Database-level validation
    status VARCHAR(20) DEFAULT 'Active'
);

-- Table 2: The Error Tracking Log (Crucial for SOC/Operations)
CREATE TABLE IF NOT EXISTS system_errors (
    error_id INT AUTO_INCREMENT PRIMARY KEY,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
    error_type VARCHAR(50),
    attempted_data TEXT,
    resolution_status VARCHAR(20) DEFAULT 'Pending'
);