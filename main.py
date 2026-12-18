
import json
import random
from datetime import datetime, timedelta

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(
    page_title="Smart Agriculture IoT",
    page_icon="🌱",
    layout="wide"
)

# This project is a software simulation.
# No physical sensors, MQTT broker, cloud service or pump is connected.

if "history" not in st.session_state:
    st.session_state.history = []

if "sensor_data" not in st.session_state:
    st.session_state.sensor_data = {
        "temp": 30.0,
        "hum": 60.0,
        "soil": 1800,
        "light": 2000
    }

if "pump_status" not in st.session_state:
    st.session_state.pump_status = False


def soil_adc_to_percent(adc):
    # Illustrative mapping: 800 = dry, 3500 = wet.
    value = ((adc - 800) / 2700) * 100
    return round(max(0, min(100, value)), 1)


def irrigation_rule(
    soil, light, rain, hour,
    soil_limit, light_limit, start_hour, end_hour
):
    if rain:
        return False, "Rain forecast: irrigation skipped."

    if not (start_hour <= hour < end_hour):
        return False, "Outside irrigation schedule."

    if soil < soil_limit and light > light_limit:
        return True, "Dry soil and light conditions are satisfied."

    return False, "Irrigation conditions are not satisfied."


st.title("🌱 IoT-Enabled Smart Agriculture Monitoring System")
st.caption("Sensor Monitoring | Irrigation Automation | Analytics | Validation")

st.info(
    "Simulation mode: sensor readings and pump operations are simulated. "
    "No physical ESP32, MQTT broker, cloud service or pump is connected."
)

# STEP 1
st.header("1. Architecture & Components")

with st.expander("View system architecture", expanded=True):
    st.code(
        """
Sensors (Soil / DHT22 / LDR)
             |
            ESP32
             |
         Wi-Fi / MQTT
             |
       Cloud / Data Layer
             |
    Dashboard + Rule Engine
             |
         Relay → Pump
        """,
        language="text"
    )

    st.write(
        "This is the proposed system architecture. "
        "The current application simulates the monitoring and decision layers."
    )

# STEP 2
st.header("2. Wiring & Safety")

wiring = pd.DataFrame([
    ["Soil Moisture Sensor", "GPIO 34", "Analog input"],
    ["DHT22", "GPIO 4", "Digital data"],
    ["LDR", "GPIO 35", "Analog input"],
    ["Relay Module", "GPIO 25", "Digital output"]
], columns=["Component", "ESP32 Pin", "Purpose"])

st.dataframe(wiring, hide_index=True, use_container_width=True)

st.warning(
    "Safety: ESP32 GPIO pins are not 5V tolerant. "
    "Use suitable voltage levels, relay isolation and an external pump supply. "
    "Never power a pump directly from an ESP32 GPIO."
)

# STEP 3
st.header("3. ESP32 Firmware Design")

with st.expander("View firmware configuration"):
    st.code(
        """
Soil Moisture Sensor: GPIO 34
DHT22: GPIO 4
LDR: GPIO 35
Relay: GPIO 25

MQTT Data Topic: farm/node1/data
MQTT Status Topic: farm/node1/status
MQTT Command Topic: farm/node1/command
        """,
        language="text"
    )

    st.caption(
        "This is the proposed firmware configuration. "
        "The Streamlit application does not execute ESP32 firmware."
    )

# STEP 4
st.divider()
st.header("4. Sensor Monitoring & MQTT Demonstration")

if st.button("Generate Simulated Sensor Reading", type="primary"):
    st.session_state.sensor_data = {
        "temp": round(random.uniform(24, 38), 1),
        "hum": round(random.uniform(40, 85), 1),
        "soil": random.randint(800, 3500),
        "light": random.randint(500, 3500)
    }

data = st.session_state.sensor_data

col1, col2, col3, col4 = st.columns(4)

col1.metric("Temperature", f"{data['temp']} °C")
col2.metric("Humidity", f"{data['hum']}%")
col3.metric("Soil Moisture", f"{soil_adc_to_percent(data['soil'])}%")
col4.metric("Light ADC", data["light"])

st.subheader("Simulated MQTT JSON Message")
st.code(json.dumps(data, indent=4), language="json")
st.caption("Example topic: farm/node1/data (simulation only)")

# STEP 5
st.divider()
st.header("5. Cloud Analytics & Data Logging")

st.info(
    "ThingSpeak and AWS IoT are possible future integrations. "
    "Currently, readings are stored only in Streamlit session memory."
)

# STEP 6
st.divider()
st.header("6. Irrigation Automation & Rules")

mode = st.radio(
    "Pump Operating Mode",
    ["Automatic", "Manual"],
    horizontal=True
)

col1, col2 = st.columns(2)

with col1:
    soil_limit = st.number_input(
        "Soil ADC threshold",
        min_value=0,
        max_value=4095,
        value=1500,
        step=100
    )

    light_limit = st.number_input(
        "Light threshold",
        min_value=0,
        max_value=4095,
        value=500,
        step=50
    )

with col2:
    start_hour = st.number_input(
        "Schedule start hour",
        min_value=0,
        max_value=23,
        value=9
    )

    end_hour = st.number_input(
        "Schedule end hour",
        min_value=1,
        max_value=24,
        value=12
    )

rain = st.checkbox("Rain forecast (simulated)")

hour = st.slider(
    "Simulated current hour",
    min_value=0,
    max_value=23,
    value=10
)

if start_hour >= end_hour:
    automatic_pump = False
    reason = "Invalid schedule: end must be after start."
else:
    automatic_pump, reason = irrigation_rule(
        data["soil"],
        data["light"],
        rain,
        hour,
        soil_limit,
        light_limit,
        start_hour,
        end_hour
    )

if mode == "Automatic":
    pump_on = automatic_pump
    st.session_state.pump_status = pump_on
    st.write("Automation decision:", reason)
else:
    pump_on = st.toggle(
        "Manually turn simulated pump ON",
        value=st.session_state.pump_status
    )
    st.session_state.pump_status = pump_on

if pump_on:
    st.success("Simulated Pump: ON")
else:
    st.warning("Simulated Pump: OFF")

st.caption("This does not operate a physical relay or pump.")

# Save a sample to history
if st.button("Save Current Reading to History"):
    flow_rate_lpm = 5.0  # Illustrative assumption only.
    estimated_water = (flow_rate_lpm / 60) if pump_on else 0.0

    st.session_state.history.append({
        "Timestamp": datetime.now(),
        "Temperature": data["temp"],
        "Humidity": data["hum"],
        "Soil ADC": data["soil"],
        "Soil Moisture %": soil_adc_to_percent(data["soil"]),
        "Light ADC": data["light"],
        "Pump State": "ON" if pump_on else "OFF",
        "Estimated Water L": round(estimated_water, 3)
    })

    st.session_state.history = st.session_state.history[-1000:]
    st.success("Reading saved to session history.")

# STEP 7
st.divider()
st.header("7. Data Visualization Dashboard")

if st.session_state.history:

    df = pd.DataFrame(st.session_state.history)
    df["Timestamp"] = pd.to_datetime(df["Timestamp"])

    recent = df[
        df["Timestamp"] >= datetime.now() - timedelta(hours=24)
    ]

    if recent.empty:
        recent = df

    st.subheader("1. Soil Moisture Trend")

    fig_soil = go.Figure()

    fig_soil.add_trace(go.Scatter(
        x=recent["Timestamp"],
        y=recent["Soil Moisture %"],
        mode="lines+markers",
        name="Soil Moisture"
    ))

    fig_soil.add_hline(
        y=30,
        line_dash="dash",
        annotation_text="Illustrative low threshold"
    )

    fig_soil.update_layout(
        yaxis_title="Soil Moisture (%)",
        height=350
    )

    st.plotly_chart(fig_soil, use_container_width=True)

    st.subheader("2. Temperature vs Humidity")

    fig_environment = go.Figure()

    fig_environment.add_trace(go.Scatter(
        x=recent["Timestamp"],
        y=recent["Temperature"],
        name="Temperature °C"
    ))

    fig_environment.add_trace(go.Scatter(
        x=recent["Timestamp"],
        y=recent["Humidity"],
        name="Humidity %",
        yaxis="y2"
    ))

    fig_environment.update_layout(
        yaxis_title="Temperature °C",
        yaxis2=dict(
            title="Humidity %",
            overlaying="y",
            side="right"
        ),
        height=350
    )

    st.plotly_chart(fig_environment, use_container_width=True)

    if len(recent) >= 2:
        correlation = recent[
            ["Temperature", "Humidity"]
        ].corr().iloc[0, 1]

        st.metric(
            "Temperature-Humidity Correlation",
            f"{correlation:.3f}"
        )

    st.subheader("3. Pump State Timeline")

    fig_pump = go.Figure()

    fig_pump.add_trace(go.Scatter(
        x=recent["Timestamp"],
        y=recent["Pump State"].map({"OFF": 0, "ON": 1}),
        mode="lines+markers",
        line_shape="hv",
        name="Pump State"
    ))

    fig_pump.update_layout(
        yaxis=dict(
            tickvals=[0, 1],
            ticktext=["OFF", "ON"],
            range=[-0.2, 1.2]
        ),
        height=300
    )

    st.plotly_chart(fig_pump, use_container_width=True)

    st.subheader("4. Estimated Water Usage")

    daily_water = (
        df.assign(Date=df["Timestamp"].dt.date)
        .groupby("Date")["Estimated Water L"]
        .sum()
    )

    fig_water = go.Figure(go.Bar(
        x=[str(day) for day in daily_water.index],
        y=daily_water.values
    ))

    fig_water.update_layout(
        yaxis_title="Estimated Water (Litres)",
        height=300
    )

    st.plotly_chart(fig_water, use_container_width=True)

    st.caption(
        "Water usage is illustrative, based on an assumed 5 L/min flow "
        "and a one-minute sample interval when saving a pump-ON record. "
        "A flow meter and actual runtime are needed for real measurements."
    )

    st.subheader("Historical Sensor Records")
    st.dataframe(df, use_container_width=True)

    st.download_button(
        "Download Sensor History CSV",
        df.to_csv(index=False).encode("utf-8"),
        file_name="sensor_history.csv",
        mime="text/csv"
    )

else:
    st.info("Save sensor readings to display charts and historical data.")

# STEP 8
st.divider()
st.header("8. Hardware Enclosure & Field Deployment")

deployment_items = [
    "IP65 enclosure selected and inspected",
    "Cable glands and suitable seals installed",
    "Sensor cables protected with outdoor conduit",
    "Desiccant pack placed inside enclosure",
    "Enclosure mounted above ground",
    "Battery protected and correctly fused",
    "Regulated power supply tested",
    "System inspected after rain"
]

for item in deployment_items:
    st.checkbox(item, key="deployment_" + item)

st.warning(
    "This is a deployment checklist, not proof of physical installation. "
    "A TP4056 alone is not a complete solar power-management system."
)

# STEP 9
st.divider()
st.header("9. Advanced Expansion Ideas")

with st.expander("pH and EC Monitoring"):
    ph = st.number_input(
        "Demonstration soil pH",
        min_value=0.0,
        max_value=14.0,
        value=6.5,
        step=0.1
    )

    ec = st.number_input(
        "Demonstration EC (mS/cm)",
        min_value=0.0,
        max_value=20.0,
        value=1.2,
        step=0.1
    )

    st.write("pH:", ph)
    st.write("EC:", ec)
    st.caption(
        "EC measures electrical conductivity; it does not identify "
        "individual nutrients. Crop-specific interpretation is required."
    )

with st.expander("Ultrasonic Tank Level"):
    tank_height = st.number_input(
        "Tank height (cm)",
        min_value=10,
        max_value=1000,
        value=100
    )

    distance = st.number_input(
        "Sensor-to-water distance (cm)",
        min_value=0,
        max_value=1000,
        value=25
    )

    if distance <= tank_height:
        fill = (tank_height - distance) / tank_height * 100
        st.metric("Tank Fill", f"{fill:.1f}%")
        st.progress(int(fill))
    else:
        st.error("Distance cannot exceed tank height.")

with st.expander("LoRa and ESP-NOW"):
    communication = st.selectbox(
        "Communication technology",
        ["Wi-Fi", "LoRa", "ESP-NOW"]
    )

    explanations = {
        "Wi-Fi": "Network-connected sensor nodes.",
        "LoRa": "Long-range, low-power remote communication.",
        "ESP-NOW": "Direct communication between compatible ESP devices."
    }

    st.info(explanations[communication])

with st.expander("TinyML Crop Health Classification"):
    st.write("Proposed workflow:")
    st.write("""
    1. Collect and label crop images.
    2. Train a classification model.
    3. Evaluate model performance.
    4. Deploy to a compatible edge device.
    5. Generate crop-health alerts.
    """)

    st.caption(
        "No trained TinyML model is connected to this project."
    )

# STEP 10
st.divider()
st.header("10. Validation & Performance Testing")

st.write(
    "Enter measurements from actual reference instruments when available. "
    "The calculations below do not independently verify physical testing."
)

with st.expander("Test 1 — Soil Moisture Accuracy", expanded=True):

    reference_soil = st.number_input(
        "Handheld reference meter (%)",
        min_value=0.1,
        max_value=100.0,
        value=40.0,
        step=0.5
    )

    iot_soil = st.number_input(
        "IoT sensor reading (%)",
        min_value=0.0,
        max_value=100.0,
        value=37.0,
        step=0.5
    )

    soil_error = (
        abs(iot_soil - reference_soil) / reference_soil
    ) * 100

    st.metric("Relative Error", f"{soil_error:.2f}%")

    if soil_error <= 10:
        st.success("Within the selected ±10% target.")
    else:
        st.warning("Outside target. Calibration is required.")

with st.expander("Test 2 — Humidity Accuracy"):

    reference_humidity = st.number_input(
        "Reference weather station humidity (%)",
        0.0, 100.0, 65.0, 0.5
    )

    iot_humidity = st.number_input(
        "DHT22 humidity (%)",
        0.0, 100.0, 62.0, 0.5
    )

    humidity_difference = abs(
        reference_humidity - iot_humidity
    )

    humidity_tolerance = st.number_input(
        "Selected tolerance (percentage points)",
        0.1, 20.0, 5.0, 0.5
    )

    st.metric(
        "Absolute Difference",
        f"{humidity_difference:.2f} percentage points"
    )

    if humidity_difference <= humidity_tolerance:
        st.success("Within selected humidity tolerance.")
    else:
        st.warning("Outside selected tolerance.")

with st.expander("Test 3 — Relay ON Duration"):

    programmed_duration = st.number_input(
        "Programmed duration (minutes)",
        0.1, 1440.0, 10.0, 0.5
    )

    measured_duration = st.number_input(
        "Manual timer measurement (minutes)",
        0.0, 1440.0, 9.8, 0.1
    )

    timing_tolerance = st.number_input(
        "Allowed timing difference (minutes)",
        0.0, 60.0, 0.5, 0.1
    )

    timing_difference = abs(
        programmed_duration - measured_duration
    )

    st.metric(
        "Timing Difference",
        f"{timing_difference:.2f} minutes"
    )

    if timing_difference <= timing_tolerance:
        st.success("Within selected timing tolerance.")
    else:
        st.warning("Outside selected timing tolerance.")

with st.expander("Test 4 — Battery Backup Runtime"):

    battery_capacity = st.number_input(
        "Battery capacity (mAh)",
        100, 50000, 2000, 100
    )

    average_current = st.number_input(
        "Average load current (mA)",
        1, 10000, 200, 10
    )

    usable_capacity = st.slider(
        "Usable battery capacity assumption (%)",
        10, 100, 80
    )

    ideal_runtime = battery_capacity / average_current

    estimated_runtime = (
        ideal_runtime * usable_capacity / 100
    )

    col1, col2 = st.columns(2)

    col1.metric("Ideal Runtime", f"{ideal_runtime:.2f} hours")
    col2.metric("Estimated Usable Runtime", f"{estimated_runtime:.2f} hours")

    st.caption(
        "This is an estimate. Measure actual runtime under the complete "
        "operating load. Battery capacity and current must refer to the "
        "same side of any voltage converter."
    )

st.subheader("Validation Summary")

validation = pd.DataFrame([
    ["Soil moisture", "Calculated comparison; physical test not verified"],
    ["Humidity", "Calculated comparison; physical test not verified"],
    ["Relay duration", "Calculated comparison; physical test not verified"],
    ["Battery backup", "Estimated runtime; physical test not verified"]
], columns=["Test", "Evidence Status"])

st.dataframe(validation, hide_index=True, use_container_width=True)

# PROJECT APPLICATIONS
st.divider()
st.header("Project Applications & Industry Context")

st.markdown("""
- Polyhouse and nursery automation.
- Smart irrigation for drip systems.
- Remote soil analytics for precision farming.
- Agricultural training labs and university demonstrations.
""")

st.info(
    "Market-size and percentage savings claims in the original project brief "
    "should be independently sourced and dated before being published as "
    "verified statistics."
)

st.write(
    "Industry examples mentioned in the project brief include "
    "John Deere, Bosch AgriTech and CropX. This student project is not "
    "affiliated with or endorsed by those companies."
)

st.divider()
st.success("All 10 project stages are documented in this application.")
st.caption(
    "IoT-Enabled Smart Agriculture Monitoring System | "
    "Software simulation and proposed hardware design"
)
