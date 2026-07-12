CREATE DATABASE IF NOT EXISTS transitops;

USE transitops;

CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,

    name VARCHAR(100) NOT NULL,

    email VARCHAR(100) UNIQUE NOT NULL,

    password VARCHAR(255) NOT NULL,

    role ENUM(
        'Fleet Manager',
        'Driver',
        'Safety Officer',
        'Financial Analyst'
    ) NOT NULL
);