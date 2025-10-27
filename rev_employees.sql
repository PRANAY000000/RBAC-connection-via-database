CREATE DATABASE IF NOT EXISTS revature;
USE revature;

DROP TABLE IF EXISTS rev_roles;
DROP TABLE IF EXISTS rev_employees;

CREATE TABLE rev_employees (
    emp_id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    full_name VARCHAR(100),
    email VARCHAR(100)
);

CREATE TABLE rev_roles (
    role_id INT AUTO_INCREMENT PRIMARY KEY,
    emp_id INT,
    role_name ENUM('reg_emp','hr','manager','server'),
    FOREIGN KEY (emp_id) REFERENCES rev_employees(emp_id) ON DELETE CASCADE
);

-- Insert 15 employees (simple passwords for demo)
INSERT INTO rev_employees (username, password, full_name, email) VALUES
('pranay', 'password123', 'Pranay Ganagalla', 'pranay@example.com'),
('uday', 'password123', 'Uday Kumar', 'uday@example.com'),
('divyesh', 'password123', 'Divyesh R', 'divyesh@example.com'),
('sampath', 'password123', 'Sampath Reddy', 'sampath@example.com'),
('lahari', 'password123', 'Lahari S', 'lahari@example.com'),
('ramya', 'password123', 'Ramya K', 'ramya@example.com'),
('navya', 'password123', 'Navya D', 'navya@example.com'),
('lalitha', 'password123', 'Lalitha M', 'lalitha@example.com'),
('joseph', 'password123', 'Joseph J', 'joseph@example.com'),
('shalani', 'password123', 'Shalani P', 'shalani@example.com'),
('pravilika', 'password123', 'Pravilika R', 'pravilika@example.com'),
('pranick', 'password123', 'Pranick T', 'pranick@example.com'),
('kusuma', 'password123', 'Kusuma L', 'kusuma@example.com'),
('ruthika', 'password123', 'Ruthika P', 'ruthika@example.com'),
('shiva', 'password123', 'Shiva G', 'shiva@example.com'),
('rithin', 'password123', 'Rithin P', 'rithin@example.com'),
('ashwin', 'password123', 'Ashwin D', 'ashwin@example.com'),
('goutham', 'password123', 'Goutham B', 'goutham@example.com'),
('syed', 'password123', 'Syed A', 'syed@example.com');

-- Assign roles
INSERT INTO rev_roles (emp_id, role_name)
SELECT emp_id, 'reg_emp' FROM rev_employees; -- everyone gets reg_emp

-- Add extra roles randomly
INSERT INTO rev_roles (emp_id, role_name) VALUES
(1, 'manager'), (2, 'hr'), (3, 'server'), (4, 'hr'),
(5, 'manager'), (6, 'server'), (7, 'hr'), (8, 'manager'),
(9, 'server'), (10, 'manager'), (11, 'server'),
(12, 'hr'), (13, 'manager'), (14, 'server'), (15, 'hr');

SELECT * FROM rev_roles;

DELETE FROM rev_roles;

SET SQL_SAFE_UPDATES = 0;

DELETE FROM rev_roles;

-- (Optional) Re-enable safe updates
SET SQL_SAFE_UPDATES = 1;

-- 1️⃣ Give everyone reg_emp role
INSERT INTO rev_roles (emp_id, role_name)
SELECT emp_id, 'reg_emp' FROM rev_employees;

-- 2️⃣ Add managers
INSERT INTO rev_roles (emp_id, role_name)
VALUES 
((SELECT emp_id FROM rev_employees WHERE username='pranay'), 'manager'),
((SELECT emp_id FROM rev_employees WHERE username='lahari'), 'manager'),
((SELECT emp_id FROM rev_employees WHERE username='joseph'), 'manager');

-- 3️⃣ Add HRs
INSERT INTO rev_roles (emp_id, role_name)
VALUES 
((SELECT emp_id FROM rev_employees WHERE username='uday'), 'hr'),
((SELECT emp_id FROM rev_employees WHERE username='ruthika'), 'hr');


INSERT INTO rev_roles (emp_id, role_name)
VALUES 
((SELECT emp_id FROM rev_employees WHERE username='divyesh'), 'server'),
((SELECT emp_id FROM rev_employees WHERE username='shiva'), 'server');




