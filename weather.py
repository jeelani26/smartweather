import requests
import sqlite3
import pandas as pd
from datetime import datetime

# ==============================
# 🔑 API CONFIG
# ==============================
API_KEY = "a48ef75e-2eaf-11f1-9fff-0242ac120004-a48ef808-2eaf-11f1-9fff-0242ac120004"

# Vijayawada coordinates
lat = 16.5062
lng = 80.6480

url = "https://api.stormglass.io/v2/weather/point"

params = {
    "lat": lat,
    "lng": lng,
    "params": "airTemperature,pressure,humidity"
}

headers = {
    "Authorization": API_KEY
}

# ==============================
# 🌐 FETCH DATA
# ==============================
print("Fetching weather data...")

response = requests.get(url, params=params, headers=headers)

if response.status_code != 200:
    print("❌ Error:", response.status_code)
    print(response.text)
    exit()

data = response.json()
print("✅ Data fetched!")

# ==============================
# ⚙️ PROCESS DATA
# ==============================
try:
    weather = data["hours"][0]

    temperature = weather["airTemperature"]["sg"]
    humidity = weather["humidity"]["sg"]
    pressure = weather["pressure"]["sg"]

except KeyError:
    print("❌ Data format error")
    exit()

weather_data = {
    "city": "Vijayawada",
    "temperature": temperature,
    "humidity": humidity,
    "pressure": pressure,
    "date_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
}

df = pd.DataFrame([weather_data])

print("\n📊 Data:")
print(df)

# ==============================
# 💾 STORE IN SQLITE
# ==============================
conn = sqlite3.connect("weather.db")

conn.execute("""
CREATE TABLE IF NOT EXISTS weather (
    city TEXT,
    temperature REAL,
    humidity REAL,
    pressure REAL,
    date_time TEXT
)
""")

df.to_sql("weather", conn, if_exists="append", index=False)

conn.commit()
conn.close()

# ==============================
# 📁 SAVE CSV
# ==============================
df.to_csv("weather_data.csv", mode='a', header=False, index=False)

print("✅ Data stored successfully!")