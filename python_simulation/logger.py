import csv
from pathlib import Path
from datetime import datetime


FIELDS = [
    "timestamp",
    "temp",
    "hum",
    "soil_adc",
    "light_adc",
    "soil_moisture_percent",
    "pump_state"
]


def append_reading(reading, output_file="sensor_log.csv"):

    path = Path(output_file)

    row = {
        "timestamp": datetime.now().isoformat(timespec="seconds"),
        **reading
    }

    write_header = not path.exists()

    with path.open("a", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=FIELDS
        )

        if write_header:
            writer.writeheader()

        writer.writerow(row)


if __name__ == "__main__":

    sample = {
        "temp": 29.5,
        "hum": 64.0,
        "soil_adc": 1720,
        "light_adc": 2100,
        "soil_moisture_percent": 34.1,
        "pump_state": "OFF"
    }

    append_reading(sample)

    print("Sample written to sensor_log.csv")
  
