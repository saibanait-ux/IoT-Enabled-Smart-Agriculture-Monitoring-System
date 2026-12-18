import random


def generate_reading():
    """Generate illustrative sensor readings."""

    return {
        "temp": round(random.uniform(24, 38), 1),
        "hum": round(random.uniform(40, 85), 1),
        "soil": random.randint(800, 3500),
        "light": random.randint(500, 3500)
    }


if __name__ == "__main__":
    print("Simulated Sensor Reading")
    print("------------------------")

    reading = generate_reading()

    for key, value in reading.items():
        print(key, ":", value)
      
