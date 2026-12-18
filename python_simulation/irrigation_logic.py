def should_irrigate(
    soil_adc,
    light_adc,
    rain_forecast,
    hour,
    soil_threshold=1500,
    light_threshold=500,
    start_hour=9,
    end_hour=12
):

    if rain_forecast:
        return False, "Rain forecast: skip irrigation."

    if not (start_hour <= hour < end_hour):
        return False, "Outside irrigation schedule."

    if soil_adc < soil_threshold and light_adc > light_threshold:
        return True, "Dry soil and light conditions met."

    return False, "Irrigation conditions not met."


if __name__ == "__main__":

    pump, reason = should_irrigate(
        soil_adc=1200,
        light_adc=1800,
        rain_forecast=False,
        hour=10
    )

    print("Pump:", "ON" if pump else "OFF")
    print("Reason:", reason)
  
