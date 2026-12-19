# Weather App

A Python-based weather application that fetches real-time weather information for any city using the Open-Meteo API.

## 📸 Preview

<img width="418" height="174" alt="image" src="https://github.com/user-attachments/assets/ac95a0dc-03e8-4429-83d7-23d5faae4730" />


## Features

- Search for weather information by city name.
- Retrieve geographical coordinates using geocoding.
- Display current temperature.
- Show relative humidity.
- Display apparent temperature (feels like).
- Show precipitation information.
- Display daytime/nighttime status.
- Automatically detect the local timezone.
- Handle invalid city names and errors.

## Technologies Used

- Python
- Requests library
- Open-Meteo API

## Installation & Usage

**1. Clone the repository**

```bash
git clone https://github.com/atiyaatif/Weather-app.git
```

**2. Navigate to the project folder**

```bash
cd "Weather App"
```

**3. Install the required dependency**

```bash
pip install requests
```

**4. Run the application**

```bash
python weather.py
```

## API

This project uses the free [Open-Meteo API](https://open-meteo.com/) for geocoding and weather data.

No API key is required.

## Future Improvements

- Add a graphical user interface (GUI).
- Display multi-day weather forecasts.
- Improve the presentation of weather information.
