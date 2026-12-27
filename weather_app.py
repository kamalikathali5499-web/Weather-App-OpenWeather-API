import requests
from getpass import getpass
from datetime import datetime

API_KEY = getpass("Enter your OpenWeather API Key: ")

def get_weather():
    city = input("Enter city name: ").strip()

    if not city:
        print("City name cannot be empty!")
        return

    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        data = response.json()

        if response.status_code != 200:
            print("Error:", data.get("message", "Unable to get weather"))
            return

        print("\n====== CURRENT WEATHER ======")
        print("City:", data["name"])
        print("Temperature:", data["main"]["temp"], "°C")
        print("Feels Like:", data["main"]["feels_like"], "°C")
        print("Weather:", data["weather"][0]["description"].title())
        print("Humidity:", data["main"]["humidity"], "%")
        print("Wind Speed:", data["wind"]["speed"], "m/s")

        forecast_url = "https://api.openweathermap.org/data/2.5/forecast"

        forecast_response = requests.get(
            forecast_url, params=params, timeout=10
        )
        forecast_data = forecast_response.json()

        if forecast_response.status_code != 200:
            print("Forecast unavailable:", forecast_data.get("message"))
            return

        print("\n====== 5 DAY FORECAST ======")

        daily = {}

        for item in forecast_data["list"]:
            day = item["dt_txt"][:10]
            time = item["dt_txt"][11:16]

            if day not in daily or abs(
                int(time[:2]) - 12
            ) < abs(int(daily[day]["dt_txt"][11:13]) - 12):
                daily[day] = item

        for day, item in list(daily.items())[:5]:
            date = datetime.strptime(day, "%Y-%m-%d")
            print("\nDate:", date.strftime("%d-%m-%Y"))
            print("Temperature:", item["main"]["temp"], "°C")
            print("Condition:", item["weather"][0]["description"].title())

    except requests.exceptions.RequestException:
        print("Network error! Check your internet connection.")

    except (KeyError, ValueError):
        print("Unable to process weather data.")


while True:
    print("\n===== WEATHER APP =====")
    print("1. Check Weather")
    print("2. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        get_weather()
    elif choice == "2":
        print("Thank you for using Weather App!")
        break
    else:
        print("Invalid choice!")