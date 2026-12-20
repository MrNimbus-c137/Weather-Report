# Weather Report

A command-line app that compares the current weather for any city from two
independent sources, [Open-Meteo](https://open-meteo.com) and
[OpenWeatherMap](https://openweathermap.org), and shows a 5-day forecast.

## Features

- Search any city in the world
- Compare current temperature and wind speed from two sources
- 5-day forecast with minimum/maximum temperature and chance of rain
- Search history saved to `history.json` and viewable from the menu
- Handles unknown cities, network failures and missing API keys without crashing

## Setup

1. Install Python 3.8 or newer.
2. Install the dependency:
   ```
   pip install -r requirements.txt
   ```
3. (Optional) Get a free API key from openweathermap.org and store it in an
   environment variable named `OPENWEATHER_API_KEY`.

   Windows:
   ```
   setx OPENWEATHER_API_KEY "your_key_here"
   ```
   Restart your terminal or editor afterwards.

   macOS / Linux:
   ```
   export OPENWEATHER_API_KEY="your_key_here"
   ```

   Without a key the app still works. OpenWeatherMap simply shows as unavailable.

## How to run

From the project folder:

```
python main.py
```

Then choose an option from the menu.

## Project structure

```
weather-report/
├── main.py            # API requests, menu and user input
├── history.py         # Saving and loading search history
├── requirements.txt   # Dependencies
└── .gitignore         # Keeps history.json and cache files out of Git
```

## How it works

`main.py` turns a city name into coordinates using the Open-Meteo geocoding
API, then requests the weather from Open-Meteo and OpenWeatherMap. It prints
the results and passes a summary to `history.py`, which appends it to
`history.json` and can load it back for the history view.

OpenWeatherMap reports wind in metres per second, so it is converted to km/h to
match Open-Meteo.

## Example session

```
Menu:
1. Search
2. Display history for the past look ups.
3. Quit
Choose between options 1-3: 1
Enter the name of the city: Ulaanbaatar
Ulaanbaatar, Mongolia
Open-Meteo: -23.6°C, wind 3.1 km/h
OpenWeatherMap: -30.93°C, wind 3.6 km/h

5-day forecast:
  2026-12-20: -24.7°C to -12.1°C, Precipitation: 0%
  2026-12-21: -21.6°C to -10.5°C, Precipitation: 0%
  2026-12-22: -25.5°C to -14.3°C, Precipitation: 0%
  2026-12-23: -24.4°C to -14.9°C, Precipitation: 6%
  2026-12-24: -27.9°C to -18.4°C, Precipitation: 5%
```

## Ideas for later

- Choose between several cities with the same name
- Switch between °C and °F
- Cache recent lookups so repeated searches don't call the APIs again