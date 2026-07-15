import requests
import json


URL = "https://api.open-meteo.com/v1/forecast"
params = {
    "latitude": 50.4501,
    "longitude": 30.5234,
    "hourly": "temperature_2m,wind_speed_10m"
}
response = requests.get(URL, params=params)
data_weather = response.json()
for i in range(5):
    print(data_weather["hourly"]["time"][i], data_weather["hourly"]["temperature_2m"][i])