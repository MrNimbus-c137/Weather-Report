import json
from pathlib import Path

def load_history(path='history.json'):
    try:
        with open(path) as file:
            return json.load(file)
    except FileNotFoundError:
        return []

def save_lookup(entry, path='history.json'):
    history = load_history(path)
    history.append(entry)
    with open(path, 'w') as file:
        json.dump(history, file, indent=2)

def show_history(path='history.json'):
    history = load_history(path)
    if not history:    
        print('No history yet.')
    for e in history:
        om = e.get("open_meteo")
        ow = e.get("openweathermap")

        print(f"{e['city']}, {e['country']}")
        print(f"  Open-Meteo:     {om['temperature']}{om['temperature_unit']}, wind {om['wind_speed']} {om['wind_unit']}")
        if ow:
            print(f"  OpenWeatherMap: {ow['temperature']}{ow['temperature_unit']}, wind {ow['wind_speed']} {ow['wind_unit']}")
        else:
            print("  OpenWeatherMap: unavailable")