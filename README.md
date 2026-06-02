# Smart Weather Monitoring System

## Overview

The Smart Weather Monitoring System is an end-to-end data engineering project that demonstrates the complete data engineering lifecycle, from data acquisition to visualization.

The system fetches weather information from a live weather API, processes the data using Python and Pandas, stores it in SQLite and CSV formats, and visualizes insights through Power BI dashboards.

This project was developed as part of the Fundamentals of Data Engineering coursework to gain practical experience with data pipelines, data storage, processing, and visualization.

## Objectives

- Collect real-time weather data from an API.
- Build a complete data engineering pipeline.
- Store structured weather data efficiently.
- Process and transform raw API responses.
- Create interactive dashboards for analysis.
- Understand the data engineering lifecycle.

## Data Engineering Lifecycle

```text
Source -> Ingest -> Store -> Process -> Visualize
```

| Stage | Technology Used |
|---|---|
| Source | Stormglass API |
| Ingest | Python Requests |
| Store | SQLite, CSV |
| Process | Pandas |
| Visualize | Power BI |

## Technologies Used

- Python
- Pandas
- Requests
- SQLite
- Stormglass API
- Power BI
- VS Code

## Project Structure

```text
SmartWeather/
|
|-- weather.py
|-- weather.db
|-- weather_data.csv
|-- multi_city_weather.csv
|-- Smart Weather Monitoring System.pdf
|
|-- demo/
|   `-- simulated_data.py
```

## Workflow

### 1. Data Collection

Weather data is collected using the Stormglass API based on latitude and longitude coordinates.

### 2. Data Ingestion

Python's Requests library fetches JSON data from the API.

### 3. Data Processing

The Pandas library extracts and structures:

- Temperature
- Humidity
- Pressure
- Timestamp

### 4. Data Storage

Processed data is stored in:

- SQLite Database
- CSV Files

### 5. Data Visualization

Power BI dashboards are created to visualize:

- Temperature Trends
- Humidity Analysis
- Pressure Monitoring

## Dashboard Features

- Temperature trend analysis
- Humidity monitoring
- Pressure tracking
- Time-based weather insights
- Interactive filtering

## Sample Output

| City | Temperature | Humidity | Pressure |
|---|---:|---:|---:|
| Vijayawada | 32.4°C | 68% | 1007 hPa |
| Hyderabad | 30.8°C | 64% | 1005 hPa |

## Future Enhancements

- Multi-city weather monitoring
- Automated scheduling using Apache Airflow
- Cloud-based storage integration
- Real-time dashboard updates
- Predictive weather analytics using machine learning

## Learning Outcomes

Through this project, I gained practical experience in:

- API integration
- Data pipeline development
- Data processing with Pandas
- Database management
- Data visualization
- End-to-end data engineering workflows

## Author

Mohammad Jeelani Mohinuddin

B.Tech Student | Data Engineering Enthusiast

## Star the Project

If you found this project useful, consider giving it a star!