-- Create database 

CREATE DATABASE FoodStore; 

-- Select database 

USE FoodStore; 

-- Create Vegetables table 
CREATE TABLE vegetables (

 id INT AUTO_INCREMENT PRIMARY KEY, 

vegetable_name VARCHAR(50) ); 

-- Insert 2 vegetables 

INSERT INTO vegetables (vegetable_name) 

VALUES 

('Carrot'), ('broccoli'), 

-- Create Fruits table 

CREATE TABLE fruits (

 id INT AUTO_INCREMENT PRIMARY KEY, 

fruit_name VARCHAR(50) ); 

-- Insert 2 fruits 

INSERT INTO fruits (fruit_name) 

VALUES 

('Apple'), ('Banana'), 

-- Create Sweets table 

CREATE TABLE sweets (
 id INT AUTO_INCREMENT PRIMARY KEY, 
sweet_name VARCHAR(50) ); 

-- Insert 2 sweets 

INSERT INTO sweets (sweet_name) 
VALUES 
('Chocolate'), ('Donut'), 

-- Display data 

SELECT * FROM vegetables; 
SELECT * FROM fruits; 
SELECT * FROM sweets;