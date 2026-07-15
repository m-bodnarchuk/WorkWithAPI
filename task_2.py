import requests
import json
import pandas as pd
import matplotlib.pyplot as plt


URL = "https://api.open-meteo.com/v1/forecast"
params = {
    "latitude": 50.4501,
    "longitude": 30.5234,
    "hourly": "temperature_2m,wind_speed_10m"
}
response = requests.get(URL, params=params)
data_weather = response.json()
# for i in range(5):
#     print(data_weather["hourly"]["time"][i], data_weather["hourly"]["temperature_2m"][i])

df = pd.DataFrame(data_weather["hourly"])
# print(df)
# temp = df["temperature_2m"]
# print(temp)
# temp_more_20 = df[df["temperature_2m"] > 20]
# temp_more_20.to_csv("temp_more_20.csv", index=False)
# print(temp_more_20)
# print(df.describe())

fig, ax = plt.subplots()
ax.plot(df["time"], df["temperature_2m"], color = "purple", marker="o")
ax.set_title("Показники температури")
ax.set_xlabel("Time")
ax.set_ylabel("Temperature")
plt.show()

