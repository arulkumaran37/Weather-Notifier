# Weather Notifier 🌦️

A simple Python application that checks the weather for **Longitude & Latitude** we gave and sends desktop notifications if rain is expected in the next 3 hours. Built using Python, `requests`, and `plyer`.


## Features

- Fetches weather data from **Open-Meteo API** (no login required)
- Checks the **next 3 hours** for rain
- Sends **desktop notifications** if rain is expected
- Handles API errors gracefully
- Can be run continuously to check every 30 minutes

---

## Requirements

- Python 
- Libraries:
  - `requests`
  - `plyer`  

Install dependencies with:
```bash
pip install requests plyer
