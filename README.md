# MediSense IoT - Real-Time Patient Health Monitoring System

A portfolio-oriented MedTech/IoT prototype that demonstrates how a microcontroller can acquire patient vital-sign readings, apply threshold-based safety checks, and send telemetry to a Python REST API for real-time monitoring.

> **Prototype disclaimer:** This is an educational engineering project, not a medical device and not intended for diagnosis or clinical use.

## Why this project
MediSense combines embedded systems and software engineering in one end-to-end workflow: **Embedded C/C++, ESP32/microcontrollers, sensor integration, IoT telemetry, Python, FastAPI, REST APIs, validation, alert logic, and a browser dashboard**.

## Architecture
`Sensors / simulated readings -> ESP32 firmware -> HTTP/JSON -> FastAPI -> validation + alert engine -> dashboard`

The repository supports two demo paths:
1. **No hardware required:** Python simulator generates realistic sample telemetry.
2. **ESP32 path:** Arduino/ESP32 firmware sends readings to the same API. The included firmware uses simulated acquisition functions until physical sensor libraries are connected.

## Features
- Collects heart rate, SpO2 and temperature readings.
- Validates incoming telemetry using typed API models.
- Flags configurable abnormal thresholds.
- Retains recent readings for live visualization.
- REST endpoints for ingestion and retrieval.
- Responsive real-time dashboard refreshed every two seconds.
- ESP32 reference firmware in C++.
- Automated API tests.

## Tech stack
- **Embedded:** ESP32, Embedded C/C++, microcontrollers, sensor integration
- **IoT:** Wi-Fi telemetry, HTTP, JSON
- **Backend:** Python, FastAPI, Pydantic, REST API
- **Frontend:** HTML, CSS, JavaScript
- **Testing:** Pytest / FastAPI TestClient

## Run without hardware
```bash
cd backend
python -m venv .venv
# macOS/Linux
source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
```
In a second terminal:
```bash
cd backend
source .venv/bin/activate
python simulator.py
```
Then serve the dashboard from the repository root:
```bash
python -m http.server 5500
```
Open `http://localhost:5500/frontend/`.

API docs are available at `http://127.0.0.1:8000/docs`.

## Hardware extension
A practical physical build can use an **ESP32**, a pulse-oximeter sensor such as MAX30102, and a compatible temperature sensor. Replace `readHeartRate`, `readSpO2`, and `readTemperature` in `firmware/medisense_esp32.ino` with readings from the chosen sensor libraries. Do not claim physical validation until you have tested the actual hardware.

## Suggested interview explanation
“I built MediSense as an end-to-end IoT health-monitoring prototype. The embedded layer acquires sensor values and sends JSON telemetry over Wi-Fi. A FastAPI service validates the data and applies threshold-based alert logic, while a lightweight dashboard visualizes recent readings. I also designed a simulation path so the software pipeline can be tested independently of hardware.”

## Resume-ready description
**MediSense IoT - Real-Time Patient Health Monitoring System**  
*Embedded C/C++ | ESP32 | Microcontrollers | IoT | Sensors | Python | FastAPI | REST APIs*
- Developed an end-to-end IoT health-monitoring prototype connecting ESP32-style sensor telemetry with a Python/FastAPI REST backend and live dashboard.
- Implemented typed telemetry validation, threshold-based alert logic, recent-reading storage and simulated sensor acquisition for hardware-independent testing.

## Next improvements
- Connect and validate physical sensors.
- Add persistent PostgreSQL/SQLite storage.
- Add authentication and device registration.
- Add MQTT for device messaging.
- Add time-series charts and alert acknowledgement.

## License
MIT
