import requests

API_KEY = "abcdef1234567890abcdef1234567890"
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

city_name = input("Enter the name of the city: ")

params = {
    "q": city_name,
    "appid": API_KEY,
    "units": "metric"
}
try:
    response = requests.get(BASE_URL, params=params)
    response.raise_for_status()
    data = response.json()

    weather_desc = data["weather"][0]["description"]
    temp_celsius = data["main"]["temp"]

    print(f"\nWeather in {city_name}:")
    print(f"Condition: {weather_desc.capitalize()}")
    print(f"Temperature: {temp_celsius:.2f}°C")

except requests.exceptions.HTTPError:
    print("City not found. Please check the name and try again.")
except requests.exceptions.RequestException as e:
    print("An error occurred while fetching weather data.")
    print(e)
