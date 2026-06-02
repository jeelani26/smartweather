import pandas as pd
import random
from datetime import datetime, timedelta

# ==============================
# 🌍 MULTIPLE CITIES
# ==============================
cities = ["Vijayawada", "Hyderabad", "Delhi", "Chennai", "Mumbai"]

# ==============================
# ⏱ GENERATE TIME SERIES DATA
# ==============================
data = []
current_time = datetime.now()

for i in range(30):  # 30 time points
    for city in cities:
        record = {
            "city": city,
            "temperature": round(random.uniform(25, 40), 2),
            "humidity": round(random.uniform(40, 90), 2),
            "pressure": round(random.uniform(990, 1020), 2),
            "date_time": (current_time - timedelta(minutes=10*i)).strftime("%Y-%m-%d %H:%M:%S")
        }
        data.append(record)

df = pd.DataFrame(data)

# ==============================
# 📁 SAVE CSV (FRESH FILE)
# ==============================
df.to_csv("multi_city_weather.csv", index=False)

print("✅ Multi-city dataset created successfully!")