# Airbnb Data Pipeline Project

This project demonstrates a complete data pipeline from raw Excel data to SQL Server, Python-based data loading, and Power BI reporting.

## Tools Used
- Python (pandas, pyodbc)
- SQL Server
- Excel
- Power BI
- Git & GitHub

## Features
- Cleans and loads multi-tab Excel data into SQL Server
- Handles nulls and data type conversions
- Builds Power BI reports from SQL Server tables

## Folder Structure
- `/data`: Raw data
- `/scripts`: Python ETL script
- `/sql`: SQL table creation (optional)
- `/reports`: Power BI dashboard

## Setup
1. Update the server name and database in `load_data.py`
2. Run script to load data
3. Open `.pbix` file and connect to your SQL Server

## Author
Alexandra Crofoot
