from sensor_simulator import generate_reading
from irrigation_logic import should_irrigate


reading = generate_reading()

pump, reason = should_irrigate(
    reading["soil"],
    reading["light"],
    rain_forecast=False,
    hour=10
)

print("=" * 45)
print("SMART AGRICULTURE SENSOR SIMULATION")
print("=" * 45)

for key, value in reading.items():
    print(key, ":", value)

print("Pump:", "ON" if pump else "OFF")
print("Decision:", reason)

print("=" * 45)
