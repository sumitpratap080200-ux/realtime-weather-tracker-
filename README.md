# realtime-weather-tracker-

# Weather App with Live OpenWeather API

A Python command-line weather application for Project 05. It retrieves live city weather and a five-day forecast from OpenWeather, parses the JSON response, and displays temperature, humidity, condition, wind speed, and forecast details.

## Features

- Current temperature in Celsius, feels-like temperature, humidity, weather description, and wind speed.
- Five-day forecast table (one entry per date, preferring a time near noon).
- Uses the `requests` library and OpenWeather REST API.
- API key is loaded from `.env`; it is not stored in source code.
- Handles unknown cities (404), invalid API keys (401), network errors, and timeouts.
- Caches each endpoint/city response for five minutes to reduce repeated requests.
- Command-line loop exits when the city input is left blank.

## Requirements

- Python 3.9 or newer
- Internet connection
- Free OpenWeather account and API key

## Setup in VS Code (Windows)

1. Extract the ZIP file.
2. Open the extracted `weather_app_project` folder in VS Code.
3. Open **Terminal → New Terminal**.
4. (Recommended) Create and activate a virtual environment:

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   If PowerShell blocks activation, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` in that terminal, then activate again. You can also use Command Prompt:

   ```cmd
   .venv\Scripts\activate.bat
   ```

5. Install dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

6. Create a file named `.env` in the same folder as `main.py`. Copy the line below into it and replace the placeholder with your own key:

   ```text
   OPENWEATHER_KEY=your_actual_api_key
   ```

   Get a key from https://openweathermap.org/api. Do not include quotes around the key. The `.env` file is ignored by Git.

7. Run the app:

   ```bash
   python main.py
   ```

8. Enter a city such as `London`, `Delhi`, or `Farrukhabad`. Press Enter on an empty city prompt to quit.

## Example terminal display

The values below are illustrative; actual results depend on the live API response and city:

```text
================================================
       LIVE WEATHER APP - OPENWEATHER
================================================

Enter city name (press Enter to exit): London

================================================
 CURRENT WEATHER: London
================================================
Temperature : 18.5 °C
Feels like  : 18.0 °C
Humidity    : 62%
Condition   : Scattered Clouds
Wind speed  : 3.1 m/s
================================================

5-DAY FORECAST: London
----------------------------------------------------------------------
DATE          TEMP         CONDITION
----------------------------------------------------------------------
30 Nov 2026   17.8 °C      Broken Clouds
01 Dec 2026   16.9 °C      Light Rain
02 Dec 2026   18.1 °C      Clear Sky
03 Dec 2026   17.2 °C      Few Clouds
04 Dec 2026   16.5 °C      Overcast Clouds
----------------------------------------------------------------------

Enter city name (press Enter to exit):
```

## API key security

- Keep the real key only in `.env`.
- Never paste the key into `main.py`, README screenshots, GitHub, or a public submission.
- `.gitignore` excludes `.env`.
- If a key is accidentally published, revoke it in the OpenWeather account and create a new one.

## Troubleshooting

- **401 Unauthorized:** verify the key and wait if it was just created; OpenWeather notes that new keys can take some time to activate.
- **404 City not found:** check the spelling or try a nearby larger city.
- **Network problem / timeout:** check your internet connection and try again.
- **No module named requests/dotenv:** activate your virtual environment and run `python -m pip install -r requirements.txt`.

## Project structure

```text
weather_app_project/
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Submission checklist

- [ ] Add your own API key to local `.env` (do not submit this file).
- [ ] Run the app and test at least five cities.
- [ ] Capture a screenshot showing a real API result.
- [ ] Submit the code and README without exposing the API key.
- [ ] Include a short note: "The API key is stored in a local `.env` file, loaded with python-dotenv, and excluded from version control using `.gitignore`."

## API endpoints used

- Current weather: `https://api.openweathermap.org/data/2.5/weather`
- Five-day forecast: `https://api.openweathermap.org/data/2.5/forecast`

Both requests use `units=metric` so temperatures are displayed in Celsius.
