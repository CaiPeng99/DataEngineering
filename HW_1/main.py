import pandas as pd
from sqlalchemy import create_engine
import os

# Get the directory where the script is located
script_dir = os.path.dirname(os.path.abspath(__file__))

# Create engine
engine = create_engine('postgresql+psycopg2://postgres:postgres@localhost:5433/ny_taxi')

# Load data using absolute paths
parquet_path = os.path.join(script_dir, 'green_tripdata_2025-11.parquet')
csv_path = os.path.join(script_dir, 'taxi_zone_lookup.csv')

df_trips = pd.read_parquet(parquet_path)
df_zones = pd.read_csv(csv_path)

# Insert into database
df_trips.to_sql('green_trips', engine, if_exists='replace', index=False)
print("green_trips table created!")

df_zones.to_sql('zones', engine, if_exists='replace', index=False)
print("zones table created!")

# print("Done!")
