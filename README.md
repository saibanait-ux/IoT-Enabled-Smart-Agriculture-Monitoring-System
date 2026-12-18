🌱 IoT-Enabled Smart Agriculture Monitoring System

An interactive Smart Agriculture Monitoring System demonstrating IoT sensor monitoring, irrigation automation logic, simulated MQTT communication, and data visualization using Python and Streamlit.

🚀 Live Demo

Explore the deployed interactive application:

🔗 https://iot-enabled-smart-agriculture-monitoring-system-5qmkpojdyhiqn7.streamlit.app/

Open the live dashboard to explore simulated sensor readings, irrigation decisions, data visualization, and validation calculations.

📌 Project Overview

Agriculture depends on efficient water management and continuous monitoring of environmental conditions.

This project demonstrates how an IoT-based smart agriculture solution can help monitor soil moisture, temperature, humidity, and light conditions while applying irrigation decision rules.

The application is developed using Python and Streamlit. It provides an interactive simulation of a smart agriculture monitoring system.

Note: This is a software-based simulation. Physical ESP32 hardware, real sensors, a live MQTT broker, and cloud IoT services are not connected.

🎯 Project Objectives

- Demonstrate smart agriculture monitoring concepts.
- Simulate environmental sensor readings.
- Apply rule-based irrigation automation.
- Demonstrate MQTT-style JSON sensor messages.
- Visualize sensor readings using interactive charts.
- Explore validation and performance calculations.
- Understand how IoT concepts can support precision agriculture.

🛠️ Technologies Used

- Python
- Streamlit
- Pandas
- Plotly
- GitHub
- Streamlit Community Cloud

📸 Project Screenshots

1. Main Dashboard Overview

"Main Dashboard" (images/dashboard-overview.png)

2. Sensor Monitoring

"Sensor Monitoring" (images/sensor-monitoring-1.png)

3. Sensor Readings

"Sensor Readings" (images/sensor-monitoring-2.png)

4. Simulated MQTT Demonstration

"MQTT Demonstration" (images/mqtt-demonstration.png)

5. Irrigation Automation and Rules

"Irrigation Automation" (images/irrigation-automation.png)

6. Data Visualization Dashboard

"Data Visualization" (images/data-visualization.png)

The dashboard includes:

- Soil moisture trend
- Temperature vs humidity
- Pump state timeline
- Estimated water usage

7. Validation and Performance Testing

"Validation Testing" (images/validation-testing.png)

The validation section demonstrates calculated comparisons and estimated performance indicators. These calculations do not represent independently verified physical hardware tests.

⚙️ Key Features

1. Sensor Monitoring

Displays simulated temperature, humidity, soil moisture, and light readings.

2. MQTT Demonstration

Displays sensor information in a simulated MQTT-style JSON message format.

3. Irrigation Automation

Demonstrates automatic and manual pump operating modes, soil moisture thresholds, scheduling, and simulated rain conditions.

4. Data Visualization

Displays interactive charts for sensor trends, environmental conditions, pump state, and estimated water usage.

5. Validation and Performance Testing

Provides example calculations for soil moisture accuracy, humidity accuracy, relay duration, and battery backup runtime.

6. Advanced Expansion Ideas

Explores possible future improvements such as pH and EC monitoring, ultrasonic tank-level monitoring, LoRa, ESP-NOW, and TinyML-based crop health classification.

📂 Project Structure

IoT-Enabled-Smart-Agriculture-Monitoring-System/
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
│   ├── dashboard-overview.png
│   ├── sensor-monitoring-1.png
│   ├── sensor-monitoring-2.png
│   ├── mqtt-demonstration.png
│   ├── irrigation-automation.png
│   ├── data-visualization.png
│   └── validation-testing.png
│
├── outputs/
│   └── sample_sensor_log.csv
│
└── python_simulation/
    ├── sensor_simulator.py
    ├── irrigation_logic.py
    ├── logger.py
    └── run_simulation.py

💻 Installation and Setup

Clone the repository:

git clone https://github.com/saibanait-ux/IoT-Enabled-Smart-Agriculture-Monitoring-System.git

Move into the project directory:

cd IoT-Enabled-Smart-Agriculture-Monitoring-System

Install the dependencies:

pip install -r requirements.txt

Run the Streamlit application:

streamlit run main.py

☁️ Deployment

The application is deployed using Streamlit Community Cloud and connected to the GitHub repository.

Live Application:

https://iot-enabled-smart-agriculture-monitoring-system-5qmkpojdyhiqn7.streamlit.app/

🌾 Potential Applications

- Smart irrigation demonstrations.
- Polyhouse and nursery automation concepts.
- Precision agriculture learning.
- Agricultural training and educational projects.
- Environmental monitoring demonstrations.

🔮 Future Improvements

- Connect real ESP32 hardware and sensors.
- Implement actual MQTT communication.
- Integrate ThingSpeak or AWS IoT.
- Add real-time cloud data storage.
- Integrate pH and EC sensors.
- Add water tank-level monitoring.
- Explore TinyML-based crop health classification.

⚠️ Current Project Limitations

This project currently operates in simulation mode.

- Sensor readings are generated through software.
- MQTT messages are demonstrations, not live broker communication.
- Pump operations are simulated.
- Cloud analytics services are not connected.
- Historical readings are maintained within the application's session.
- Validation results are calculations, not physical test results.

👨‍💻 Author

Sai Banait

GitHub: https://github.com/saibanait-ux

---

⭐ If you find this project interesting, feel free to explore the repository and try the live dashboard.

Live Demo: https://iot-enabled-smart-agriculture-monitoring-system-5qmkpojdyhiqn7.streamlit.app/
