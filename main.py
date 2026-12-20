import os
import requests
from history import save_lookup
from history import show_history

API_KEY = os.environ.get("OPENWEATHER_API_KEY")

def get_json(url, params):
    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.HTTPError as error:
        print(f"The server rejected the request (status {error.response.status_code}).")
        return None
    except requests.exceptions.RequestException:
        print("Couldn't reach the weather service. Please check your connection.")
        return None

def get_openweather(lat, lon):
    if not API_KEY:
        print("OPENWEATHER_API_KEY is not set.")
        return None
    params = {"lat": lat, "lon": lon, "appid": API_KEY, "units": "metric"}
    return get_json("https://api.openweathermap.org/data/2.5/weather", params)

geo_url = "https://geocoding-api.open-meteo.com/v1/search"
def lookup_city(city):
    params = {"name": city, "count": 1}
    data = get_json(geo_url, params)
    if data is None:
        return
    results = data.get("results", [])

    if not results:
        print("No city found by that name. Please check the spelling.")
        return

    place = results[0] 
    
    weather_url = "https://api.open-meteo.com/v1/forecast"
    weather_params = {
        "latitude": place["latitude"],
        "longitude": place["longitude"],
        "current": "temperature_2m,wind_speed_10m",
        "daily": "temperature_2m_max,temperature_2m_min,precipitation_probability_max",
        "timezone": "auto",
        "forecast_days": 5,
    }

    report = get_json(weather_url, weather_params)
    if report is None:
        return
    current_unit = report['current_units']
    current = report['current']
    temperature = current['temperature_2m'] 
    temperature_unit = current_unit['temperature_2m']
    wind_unit = current_unit['wind_speed_10m']
    wind_speed = current['wind_speed_10m']

    ow = get_openweather(place["latitude"], place["longitude"])

    daily = report["daily"]




    if ow:
        ow_data = {
            "temperature": ow["main"]["temp"],
            "temperature_unit": "°C",
            "wind_speed": round(ow["wind"]["speed"] * 3.6, 1),
            "wind_unit": "km/h",
        }
    else:
        ow_data = None

    country = place.get("country", "unknown")
    entry_history = {
        "city": place["name"],
        "country": country,
        "open_meteo": {
            "temperature": temperature,
            "temperature_unit": temperature_unit,
            "wind_speed": wind_speed,
            "wind_unit": wind_unit,
        },
        "openweathermap": ow_data,
    }
    
    save_lookup(entry_history) 
    print(f"{place["name"]}, {country}")
    print(f"Open-meteo: {temperature}{temperature_unit}, wind {wind_speed} {wind_unit}")

    if ow_data:
        print(f"OpenWeatherMap: {ow_data['temperature']}{ow_data['temperature_unit']}, wind {ow_data['wind_speed']} {ow_data['wind_unit']}")
    else:
        print("OpenWeatherMap: unavailable")
    
    print("\n5-day forecast:")
    for date, high, low, rain in zip(daily["time"], daily["temperature_2m_max"], daily["temperature_2m_min"], daily['precipitation_probability_max']):
        print(f"  {date}: {low}{temperature_unit} to {high}{temperature_unit}, Precipitation: {rain}% ")


running = True
while running:

    print('Menu: ')
    print('1. Search')
    print('2. Display history for the past look ups.')
    print('3. Quit')

    choice = input('Choose between options 1-3: ').strip()

    if choice == '1':
        city = input("Enter the name of the city: ").strip()
        lookup_city(city)

    elif choice == '2':
        show_history()

    elif choice == '3':
        print('Goodbye')
        running = False
    else:
        print('Please choose an option 1-3')


    
   