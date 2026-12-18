🌱 IoT-Enabled Smart Agriculture Monitoring System

📌 Project Overview

The IoT-Enabled Smart Agriculture Monitoring System is a Python-based smart farming project designed to demonstrate how Internet of Things (IoT) technology can improve agricultural monitoring, irrigation management, and resource utilization.

The project simulates environmental sensor readings, monitors soil conditions, applies irrigation automation rules, and displays sensor information through an interactive Streamlit dashboard.

It also documents a proposed ESP32-based IoT architecture, MQTT communication, cloud analytics, hardware deployment, advanced extensions, and system validation procedures.

Note: The current implementation is a software simulation. Physical sensors, ESP32 hardware, MQTT broker, cloud services, and water pump are not connected.

---

🎯 Project Objectives

- Monitor soil moisture and environmental conditions.
- Simulate temperature, humidity, and light sensor readings.
- Demonstrate an ESP32-based IoT architecture.
- Implement rule-based irrigation automation.
- Visualize sensor data using an interactive dashboard.
- Maintain sensor history and export data as CSV.
- Demonstrate performance validation calculations.
- Explore advanced smart agriculture technologies.

---

🏗️ System Architecture

Soil Moisture Sensor
DHT22 Temperature & Humidity
LDR Light Sensor
        |
        v
      ESP32
        |
        v
   Wi-Fi / MQTT
        |
        v
 Cloud / Data Layer
        |
        v
 Dashboard + Rule Engine
        |
        v
    Relay Module
        |
        v
     Water Pump

The architecture represents the proposed real-world system design. The current Python application simulates the sensor monitoring and irrigation decision-making processes.

---

🛠️ Technologies Used

Technology| Purpose
Python| Programming and sensor simulation
Streamlit| Interactive web dashboard
Pandas| Data handling and analysis
Plotly| Data visualization
GitHub| Project hosting and version control
ESP32| Proposed IoT microcontroller
MQTT| Proposed communication protocol
ThingSpeak / AWS IoT| Future cloud integration

---

✨ Project Features

1. Architecture and Component Design

- IoT system architecture.
- ESP32 microcontroller design.
- Soil moisture, DHT22, and LDR sensors.
- Relay-based irrigation control concept.

2. Wiring and Safety

- ESP32 GPIO pin configuration.
- Sensor wiring documentation.
- Relay connection concept.
- Electrical safety considerations.

3. ESP32 Firmware Design

- Sensor pin configuration.
- Wi-Fi connectivity concept.
- MQTT topic structure.
- JSON sensor data format.

4. Sensor Monitoring and MQTT Demonstration

- Simulated sensor data generation.
- Temperature and humidity monitoring.
- Soil moisture and light readings.
- JSON-formatted sensor messages.

Example MQTT topics:

farm/node1/data
farm/node1/status
farm/node1/command

5. Cloud Analytics and Data Logging

- Sensor data history.
- CSV data export.
- Data analytics concepts.
- Future ThingSpeak and AWS IoT integration.

6. Irrigation Automation

The system demonstrates automatic and manual irrigation control using configurable conditions.

Example irrigation rule:

if soil < 1500 and light > 500:
    pump = "ON"
else:
    pump = "OFF"

Additional conditions include irrigation scheduling and simulated rain forecasts.

7. Data Visualization Dashboard

The Streamlit dashboard displays:

- Soil moisture trends.
- Temperature and humidity.
- Pump activity timeline.
- Estimated water consumption.
- Historical sensor readings.
- Downloadable CSV records.

8. Hardware Enclosure and Deployment

Proposed field deployment considerations:

- IP65 weather-resistant enclosure.
- Cable protection and sealing.
- Desiccant for moisture control.
- Protected sensor wiring.
- Suitable battery and power management.

9. Advanced Expansion Ideas

Possible future extensions:

- pH sensor for soil acidity monitoring.
- EC sensor for electrical conductivity.
- Ultrasonic sensor for water tank monitoring.
- LoRa for long-range communication.
- ESP-NOW for communication between ESP devices.
- TinyML for crop-health classification.

10. Validation and Performance Testing

The application demonstrates calculations for:

Test| Purpose
Soil Moisture Accuracy| Compare readings with a handheld reference meter
Humidity Accuracy| Compare readings with a reference weather station
Relay ON Duration| Compare programmed duration with a manual timer
Battery Backup| Estimate operating time using battery capacity and current

The soil moisture demonstration uses a selected ±10% relative-error target.

These are validation calculations, not verified physical test results.

---

📂 Project Structure

IoT-Enabled-Smart-Agriculture/
│
├── main.py
├── README.md
├── requirements.txt
├── .gitignore
├── PROJECT_CONTENTS.txt
│
├── dashboard/
│   └── dashboard.py
│
├── data/
│   └── sensor_log.csv
│
├── images/
│   ├── system_architecture.svg
│   └── circuit_overview.svg
│
├── outputs/
│   └── sample_sensor_log.csv
│
└── python_simulation/
    ├── sensor_simulator.py
    ├── irrigation_logic.py
    ├── logger.py
    └── run_simulation.py

---

▶️ Installation and Execution

Step 1: Clone the Repository

git clone https://github.com/saibanait-ux/IoT-Enabled-Smart-Agriculture.git

Step 2: Install Dependencies

pip install -r requirements.txt

Step 3: Run the Streamlit Dashboard

streamlit run main.py

Step 4: Run the Python Simulation

cd python_simulation
python run_simulation.py

---

☁️ Deployment

The Streamlit dashboard can be deployed using Streamlit Community Cloud.

1. Upload the project to GitHub.
2. Open Streamlit Community Cloud.
3. Connect your GitHub repository.
4. Select the repository branch.
5. Set the main application file to "main.py".
6. Deploy the application.

---

📊 Sample Sensor Data

Parameter| Example Value
Temperature| 29.5 °C
Humidity| 64%
Soil ADC| 1720
Light ADC| 2100
Soil Moisture| 34.1%
Pump Status| OFF

These are illustrative sample readings generated for demonstration.

---

🌍 Real-World Applications

- Polyhouse and nursery automation.
- Smart irrigation for drip systems.
- Remote soil monitoring.
- Precision farming.
- Agricultural training laboratories.
- University IoT demonstrations.

🏭 Industry Context

Companies working in related agricultural technology areas include:

- John Deere
- Bosch AgriTech
- CropX

These companies provide examples of industry interest in connected agricultural monitoring and precision farming. This student project is independent and is not affiliated with these companies.

---

⚠️ Project Limitations

- No physical ESP32 or sensors are connected.
- MQTT communication is not connected to a real broker.
- No live cloud storage is configured.
- Rain forecast information is simulated.
- Pump and relay operations are simulated.
- Sensor history is session-based.
- Water consumption is estimated, not physically measured.
- No trained TinyML model is included.
- Hardware accuracy and battery runtime have not been physically tested.

---

🚀 Future Improvements

- Integrate real ESP32 hardware.
- Connect physical soil moisture and environmental sensors.
- Implement live MQTT communication.
- Add persistent database storage.
- Integrate a live weather API.
- Add water-flow and tank-level sensors.
- Implement battery monitoring.
- Train and deploy a TinyML crop-health model.
- Conduct real-world field testing.

---

📌 Project Status

Completed: Software simulation, dashboard, irrigation decision logic, data visualization, project documentation, and validation calculations covering all 10 project stages.

Future Work: Physical hardware integration, live IoT communication, cloud connectivity, and real-world performance testing.

---

👨‍💻 Author

Sai Devendra Banait

GitHub: "saibanait-ux" (https://github.com/saibanait-ux)

Project Domain: Internet of Things | Python | Smart Agriculture | Data Analytics | Automation

⭐ If you find this project interesting, consider giving the repository a star.
