import requests
from datetime import datetime 

city = input("Enter city: ")
url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1"
response = requests.get(url)
data = response.json()
try: 
    latitude = data["results"][0]["latitude"]
    longitude = data["results"][0]["longitude"]
except (IndexError, KeyError):
    print("City not found")
    exit()

weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m,relative_humidity_2m,apparent_temperature,is_day,precipitation&timezone=auto"
weather_response = requests.get(weather_url)
weather_data = weather_response.json()

temperature = weather_data["current"]["temperature_2m"]
time = weather_data["current"]["time"]
time = datetime.fromisoformat(time)
humidity = weather_data["current"]["relative_humidity_2m"]
apparent_temperature = weather_data["current"]["apparent_temperature"]
precipitation = weather_data["current"]["precipitation"]
is_day = weather_data["current"]["is_day"]

print(f"Temperature in {city}: {temperature}°C")
print(f"Current time in {city}: {time.strftime('%I:%M %p').lstrip('0')}")
print(f"The humidity in {city}: {humidity}%")
print(f"The apparent temperature in {city}: {apparent_temperature}°C")
if is_day == 1:
    print(f"It is daytime in {city}")
else:
    print(f"It is nighttime in {city}")
print(f"The precipitation in {city}: {precipitation}mm")



