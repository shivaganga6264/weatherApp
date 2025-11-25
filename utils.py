from datetime import datetime

def unix_to_time(ts: int, tz_offset: int = 0):
    # Convert UNIX timestamp to local time string (HH:MM)
    dt = datetime.utcfromtimestamp(ts + tz_offset)
    return dt.strftime("%H:%M")

def get_icon_url(icon_code: str):
    return f"http://openweathermap.org/img/wn/{icon_code}@2x.png"

def process_forecast_data(forecast_json, units: str = "metric"):
    import pandas as pd
    records = []
    for entry in forecast_json["list"]:
        dt = datetime.fromtimestamp(entry["dt"])
        temp = entry["main"]["temp"]
        records.append({"datetime": dt, "temp": temp})
    df = pd.DataFrame(records)
    return df

