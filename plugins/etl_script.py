import pandas as pd
import requests
import logging
from postgres_client import PostgresClient
import config  # ensure this exists and has your queries

logging.basicConfig(level=logging.INFO)

url = "https://weatherapi-com.p.rapidapi.com/current.json"
headers = {
    "X-RapidAPI-Key": "<< to be updated >>",
    "X-RapidAPI-Host": "weatherapi-com.p.rapidapi.com"
}

cities = [
    {"name": "Chennai", "lat_long": "13.08,80.27"},
    {"name": "Bangalore", "lat_long": "12.97,77.59"},
    {"name": "New Delhi", "lat_long": "28.61,77.21"},
    {"name": "Pune", "lat_long": "18.52,73.86"},
    {"name": "Bombay", "lat_long": "19.08,72.88"},
    {"name": "Jaipur", "lat_long": "26.91,75.79"},
    {"name": "Hyderabad", "lat_long": "17.39,78.49"},
    {"name": "Ahmedabad", "lat_long": "23.02,72.57"},
    {"name": "Lucknow", "lat_long": "26.85,80.95"},
    {"name": "Calcutta", "lat_long": "22.57,88.36"}
]

def get_weather_dataset():
    weather_df = pd.DataFrame()
    for city in cities:
        print(f"Fetching Results for City - {city['name']} :: ")
        querystring = {"q": city['lat_long']}
        response = requests.get(url, headers=headers, params=querystring)
        flat_response = pd.json_normalize(response.json())
        city_df = flat_response[['location.name', 'location.region', 'location.country', 
                                'location.lat', 'location.lon', 'location.tz_id', 
                                'current.temp_c', 'current.temp_f', 'current.condition.text',
                                'current.condition.icon', 'current.wind_kph', 
                                'current.pressure_in', 'current.precip_in', 
                                'current.humidity', 'current.cloud', 
                                'current.last_updated_epoch']]
        weather_df = pd.concat([weather_df, city_df], ignore_index=True)
    logging.info(f"Weather DF generated with {len(weather_df)} rows!")
    return weather_df

def run_etl():
    logging.info("Running ETL script")
    
    # 1. Get data
    weather_df = get_weather_dataset()
    
    # 2. Connect to Postgres
    postgres_client = PostgresClient(
        host="postgres-mstr",
        dbname="vramsdb",
        username="admin",
        password="root"
    )
    
    # 3. Create table
    
    # 3. Create table
    with open("/opt/airflow/dags/weather/weather_create_query.sql", "r") as f:
        weather_create_query = f.read()

    postgres_client.execute_query(weather_create_query)

    # 4. Load insert query only once
    with open("/opt/airflow/dags/weather/weather_insert_query.sql", "r") as f:
        weather_insert_query = f.read()

    # 5. Insert data rows
    for idx, row in weather_df.iterrows():
        postgres_client.execute_query(weather_insert_query, list(row))

    postgres_client.connection_close()
    logging.info("ETL Script executed successfully!")

