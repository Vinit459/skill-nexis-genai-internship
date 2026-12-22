# Week 4 - Weather App (API practice)
# Open-Meteo free API hai, isme API key nahi lagti.
# City ka naam do, program uski location dhundh kar weather batayega.

import requests


def city_ki_location(city):
    url = "https://geocoding-api.open-meteo.com/v1/search"
    params = {"name": city, "count": 1}
    try:
        data = requests.get(url, params=params, timeout=10).json()
    except requests.exceptions.RequestException:
        return None
    results = data.get("results")
    if not results:
        return None
    return results[0]  # pehla result


def weather_batao(city):
    jagah = city_ki_location(city)
    if jagah is None:
        print("City nahi mili ya internet band hai.")
        return
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": jagah["latitude"],
        "longitude": jagah["longitude"],
        "current": "temperature_2m,wind_speed_10m",
    }
    try:
        data = requests.get(url, params=params, timeout=10).json()
    except requests.exceptions.RequestException:
        print("Weather nahi mil paya, internet check karo.")
        return
    current = data["current"]
    print(jagah["name"], "ka weather:")
    print("Temperature:", current["temperature_2m"], "degree Celsius")
    print("Hawa ki speed:", current["wind_speed_10m"], "km/h")


if __name__ == "__main__":
    city = input("City ka naam likho (jaise Pune): ")
    weather_batao(city)
