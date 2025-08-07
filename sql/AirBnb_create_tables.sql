CREATE DATABASE AirBnb
GO 

USE AirBnb;
GO

CREATE TABLE Host (
    host_id INT PRIMARY KEY,
    host_name VARCHAR(50),
    host_since DATE,
    accumulated_host_listing_count INT
);

CREATE TABLE Neighborhood (
    neighborhood VARCHAR(50) PRIMARY KEY,
    city VARCHAR(20),
    state VARCHAR(2),
	market VARCHAR(20),
	country VARCHAR(30)    
);

CREATE TABLE Property (
    id INT PRIMARY KEY,
    property_description VARCHAR(MAX),
    address VARCHAR(255),
    zipcode VARCHAR(5),
    latitude FLOAT,
    longitude FLOAT,
    room_type VARCHAR(50),
    accommodates INT,
    bathrooms INT,
    bedrooms INT,
    beds INT,
    bed_type VARCHAR(50),
    square_feet INT,
    guests_included INT,
    availability_30 INT,
    first_review DATE,
	accumulated_number_of_reviews INT,
    last_review DATE,
    host_id INT FOREIGN KEY REFERENCES Host(host_id),
    neighborhood VARCHAR(50) FOREIGN KEY REFERENCES neighborhood(neighborhood)
);

CREATE TABLE Transactions (
    transaction_date DATE,
    id INT FOREIGN KEY REFERENCES Property(id),
    price_per_night DECIMAL(10,2),
    extra_people_fee DECIMAL(10,2),
	nights_stayed INT,
	total_cost DECIMAL(10,2)
);
