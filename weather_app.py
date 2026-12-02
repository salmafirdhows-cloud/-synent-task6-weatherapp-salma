
import requests
from datetime import datetime

# API endpoints
GEO_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"

# Weather condition descriptions
WEATHER_CODES = {
    0: "Clear sky",
    1: "Mainly clear",
    2: "Partly cloudy",
    3: "Overcast",
    45: "Fog",
    48: "Depositing rime fog",
    51: "Light drizzle",
    53: "Moderate drizzle",
    55: "Dense drizzle",
    56: "Freezing drizzle",
    57: "Heavy freezing drizzle",
    61: "Slight rain",
    63: "Moderate rain",
    65: "Heavy rain",
    66: "Freezing rain",
    67: "Heavy freezing rain",
    71: "Slight snowfall",
    73: "Moderate snowfall",
    75: "Heavy snowfall",
    77: "Snow grains",
    80: "Slight rain showers",
    81: "Moderate rain showers",
    82: "Violent rain showers",
    85: "Slight snow showers",
    86: "Heavy snow showers",
    95: "Thunderstorm",
    96: "Thunderstorm with slight hail",
    99: "Thunderstorm with heavy hail"
}

def get_city():
    city = input("\nEnter city name: ").strip()

    if not city:
        print("Please enter a valid city name.")
        return None

    params = {
        "name": city,
        "count": 10,
        "language": "en",
        "format": "json"
    }

    response = requests.get(GEO_URL, params=params, timeout=15)
    response.raise_for_status()

    data = response.json()
    locations = data.get("results", [])

    if not locations:
        print("City not found. Please try another city.")
        return None

    # Display matching locations
    print("\nMatching locations:")
    print("-" * 45)

    for index, location in enumerate(locations, start=1):
        name = location.get("name", "Unknown")
        country = location.get("country", "Unknown")
        region = location.get("admin1", "")

        print(f"{index}. {name}, {region}, {country}")

    print("-" * 45)

    # Let the user select the correct location
    while True:
        try:
            choice = int(input("Select your city number: "))

            if 1 <= choice <= len(locations):
                return locations[choice - 1]

            print("Invalid selection. Choose a number from the list.")

        except ValueError:
            print("Please enter a valid number.")

def get_temperature_unit():
    print("\nChoose temperature unit:")
    print("1. Celsius (°C)")
    print("2. Fahrenheit (°F)")

    while True:
        choice = input("Enter choice (1 or 2): ").strip()

        if choice == "1":
            return "celsius", "°C"

        elif choice == "2":
            return "fahrenheit", "°F"

        else:
            print("Invalid choice. Please select 1 or 2.")

def get_weather(latitude, longitude, unit):
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,relative_humidity_2m,weather_code,wind_speed_10m",
        "daily": "weather_code,temperature_2m_max,temperature_2m_min,sunrise,sunset",
        "temperature_unit": unit,
        "timezone": "auto",
        "forecast_days": 7
    }

    response = requests.get(WEATHER_URL, params=params, timeout=15)
    response.raise_for_status()

    return response.json()

def display_current_weather(location, weather, symbol):
    current = weather["current"]

    city_name = location.get("name", "Unknown")
    country = location.get("country", "Unknown")

    temperature = current["temperature_2m"]
    humidity = current["relative_humidity_2m"]
    weather_code = current["weather_code"]
    wind_speed = current["wind_speed_10m"]

    condition = WEATHER_CODES.get(weather_code, "Unknown condition")

    print("\n" + "=" * 50)
    print("               CURRENT WEATHER")
    print("=" * 50)

    print(f"Location       : {city_name}, {country}")
    print(f"Temperature    : {temperature}{symbol}")
    print(f"Condition      : {condition}")
    print(f"Humidity       : {humidity}%")
    print(f"Wind Speed     : {wind_speed} km/h")
    print(f"Last Updated   : {current['time']}")

    print("=" * 50)

def display_forecast(weather, symbol):
    daily = weather["daily"]

    dates = daily["time"]
    max_temps = daily["temperature_2m_max"]
    min_temps = daily["temperature_2m_min"]
    weather_codes = daily["weather_code"]
    sunrises = daily["sunrise"]
    sunsets = daily["sunset"]

    print("\n" + "=" * 75)
    print("                         7-DAY WEATHER FORECAST")
    print("=" * 75)

    for index in range(len(dates)):
        date = datetime.strptime(dates[index], "%Y-%m-%d")
        day_name = date.strftime("%A")

        condition = WEATHER_CODES.get(
            weather_codes[index],
            "Unknown condition"
        )

        print(f"\n{day_name} - {dates[index]}")
        print(f"Condition       : {condition}")
        print(f"Maximum Temp    : {max_temps[index]}{symbol}")
        print(f"Minimum Temp    : {min_temps[index]}{symbol}")
        print(f"Sunrise         : {sunrises[index].split('T')[1]}")
        print(f"Sunset          : {sunsets[index].split('T')[1]}")
        print("-" * 75)

def main():
    print("\n" + "=" * 50)
    print("                 WEATHER APP")
    print("=" * 50)
    print("Get current weather and a 7-day forecast!")

    try:
        # Step 1: Get city information
        location = get_city()

        if location is None:
            return

        latitude = location["latitude"]
        longitude = location["longitude"]

        # Step 2: Select temperature unit
        unit, symbol = get_temperature_unit()

        # Step 3: Fetch weather information
        print("\nFetching weather information...")

        weather = get_weather(latitude, longitude, unit)

        # Step 4: Display current weather
        display_current_weather(location, weather, symbol)

        # Step 5: Display 7-day forecast
        display_forecast(weather, symbol)

        print("\nWeather report generated successfully!")

    except requests.exceptions.Timeout:
        print("\nRequest timed out. Please try again.")

    except requests.exceptions.ConnectionError:
        print("\nInternet connection error. Check your connection.")

    except requests.exceptions.HTTPError as error:
        print("\nAPI returned an HTTP error:", error)

    except requests.exceptions.RequestException as error:
        print("\nAPI Error:", error)

    except (KeyError, IndexError, ValueError, TypeError):
        print("\nUnable to process weather data. Please try again.")

    except KeyboardInterrupt:
        print("\n\nWeather App closed by user.")

if __name__ == "__main__":
    main()