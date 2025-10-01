import requests
import time
from plyer import notification

LAT, LON = 11.0150, 76.3244
API_URL = "https://api.open-meteo.com/v1/forecast"

def check_weather():
    
    params = {
        "latitude": LAT,
        "longitude": LON,
        "hourly": "precipitation",
        "forecast_days": 1,
        "timezone": "Asia/Kolkata"
    }



    try:
        resp = requests.get(API_URL, params=params, timeout=10)
        data = resp.json()
        print("API called, got data")
        times = data["hourly"]["time"]
        precipitation = data["hourly"]["precipitation"]
        next_hours = zip(times[:3], precipitation[:3])
        will_rain = any(p > 0 for _, p in next_hours)

        if will_rain:
            notification.notify(
                title="Weather Alert for Coimbatore",
                message="Rain expected in the next 3 hours!",
                timeout=8
            )
        else:
            print("No rain expected in next 3 hours.")
            print("Next 3 hours precipitation:", precipitation[:3])

    except Exception as e:
        print("Error in fetching weather:", e)
        notification.notify(
            title="Weather Alert for Coimbatore",
            message="Error fetching weather data.",
            timeout=8
        )


if __name__ == "__main__":
    while True:
        check_weather()
        time.sleep(1800) 

