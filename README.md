# 🌦️ Weather Forecast Application

A Python-based Weather Forecast Application that retrieves real-time weather information and a 7-day weather forecast using the Open-Meteo API.

Users can search for cities, select the correct location from matching results, choose their preferred temperature unit, and view detailed weather information.

## 🚀 Features

- **City Search:** Search for cities around the world.
- **Location Selection:** Displays matching cities with their region and country, allowing users to select the correct location.
- **Current Weather:** Retrieves:
  - Temperature
  - Weather conditions
  - Relative humidity
  - Wind speed
  - Last updated time
- **7-Day Weather Forecast:** Displays:
  - Daily maximum temperature
  - Daily minimum temperature
  - Weather conditions
  - Sunrise time
  - Sunset time
- **Temperature Conversion:** Choose between Celsius (°C) and Fahrenheit (°F).
- **Error Handling:** Handles invalid inputs, network errors, timeouts, and API errors.
- **Automatic Timezone Detection:** Uses the selected location's local timezone for weather information.

## 🛠️ Technologies Used

- **Python 3** – Main programming language.
- **Requests** – Fetches weather and geolocation data from APIs.
- **Open-Meteo Geocoding API** – Retrieves city coordinates and location details.
- **Open-Meteo Weather API** – Provides current weather and daily forecasts.
- **Datetime** – Formats dates and displays weekday names.

## 🌐 APIs Used

**1. Open-Meteo Geocoding API**

Used to search for cities and retrieve their geographic coordinates.

https://geocoding-api.open-meteo.com/v1/search

**2. Open-Meteo Forecast API**

Used to retrieve current weather information and 7-day forecasts.

https://api.open-meteo.com/v1/forecast

## 📁 Project Structure

```text
WeatherApp/
│
├── weather_app.py
└── README.md
```

## ⚙️ Installation & Setup

**1. Clone the repository**

```bash
git clone <your-repository-url>
```

**2. Navigate to the project directory**

```bash
cd WeatherApp
```

**3. Install the required dependency**

```bash
pip install requests
```

**4. Run the application**

```bash
python weather_app.py
```

## 💻 How to Use

1. Run the Python application.
2. Enter the name of a city.
3. Select the correct location from the matching results.
4. Choose Celsius or Fahrenheit.
5. View the current weather report.
6. Explore the complete 7-day weather forecast.

## 🔍 Example Output

```text
==================================================
                 WEATHER APP
==================================================
Get current weather and a 7-day forecast!

Enter city name: Bengaluru

Matching locations:
---------------------------------------------
1. Bengaluru, Karnataka, India
---------------------------------------------

Select your city number: 1

Choose temperature unit:
1. Celsius (°C)
2. Fahrenheit (°F)

Enter choice (1 or 2): 1

Fetching weather information...

==================================================
               CURRENT WEATHER
==================================================

Location       : Bengaluru, India
Temperature    : 25.0°C
Condition      : Partly cloudy
Humidity       : 65%
Wind Speed     : 12.0 km/h

==================================================
```

*The output above is illustrative. Actual weather values depend on live API data.*

## 🎯 Learning Outcomes

Through this project, I gained practical experience in:

- Working with third-party REST APIs.
- Sending HTTP GET requests using Python.
- Processing JSON responses.
- Handling geographic coordinates and location data.
- Implementing user input validation.
- Handling API exceptions and network errors.
- Working with date and time formatting.
- Building an interactive command-line application.

## 📌 Future Improvements

- Weather condition icons and visual indicators.
- Hourly weather forecasts.
- Weather data caching.
- Graphical user interface (GUI).
- Weather alerts and notifications.

## 🔒 Data & API Information

This application uses the Open-Meteo API to retrieve weather information. An API key is not required for the public API's standard non-commercial use. Refer to the official Open-Meteo website for usage terms and licensing information.

## 👩‍💻 Author

**Developed as part of a Python Internship Project.**