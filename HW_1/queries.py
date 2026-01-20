import pandas as pd
from sqlalchemy import create_engine

engine = create_engine('postgresql+psycopg2://postgres:postgres@localhost:5433/ny_taxi')

# Question 3: Short trips (≤ 1 mile)
q3 = """
SELECT COUNT(*) as count
FROM green_trips
WHERE lpep_pickup_datetime >= '2025-11-01'
  AND lpep_pickup_datetime < '2025-12-01'
  AND trip_distance <= 1;
"""

# Question 4: Longest trip per day
q4 = """
SELECT DATE(lpep_pickup_datetime) AS pickup_day,
       MAX(trip_distance) AS max_distance
FROM green_trips
WHERE trip_distance < 100
GROUP BY DATE(lpep_pickup_datetime)
ORDER BY max_distance DESC
LIMIT 1;
"""

# Question 5: Biggest pickup zone on Nov 18
q5 = """
SELECT z."Zone",
       SUM(g.total_amount) AS total
FROM green_trips g
JOIN zones z ON g."PULocationID" = z."LocationID"
WHERE DATE(g.lpep_pickup_datetime) = '2025-11-18'
GROUP BY z."Zone"
ORDER BY total DESC
LIMIT 1;
"""

# Question 6: Largest tip from East Harlem North
q6 = """
SELECT zdo."Zone" AS dropoff_zone,
       MAX(g.tip_amount) AS max_tip
FROM green_trips g
JOIN zones zpu ON g."PULocationID" = zpu."LocationID"
JOIN zones zdo ON g."DOLocationID" = zdo."LocationID"
WHERE zpu."Zone" = 'East Harlem North'
  AND g.lpep_pickup_datetime >= '2025-11-01'
  AND g.lpep_pickup_datetime < '2025-12-01'
GROUP BY zdo."Zone"
ORDER BY max_tip DESC
LIMIT 1;
"""

# Run all queries
print("Question 3: Short trips (≤ 1 mile)")
print(pd.read_sql(q3, engine))
print()

print("Question 4: Day with longest trip")
print(pd.read_sql(q4, engine))
print()

print("Question 5: Biggest pickup zone on Nov 18")
print(pd.read_sql(q5, engine))
print()

print("Question 6: Largest tip dropoff zone")
print(pd.read_sql(q6, engine))