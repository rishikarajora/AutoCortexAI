# 🚗 AutoCortex AI

### Road Hazard Intelligence Platform using Edge AI and Connected Vehicle Memory

AutoCortex AI is a prototype intelligent transportation system designed to improve road safety through hazard detection, road memory creation, route risk prediction, and connected vehicle intelligence.

The system allows one vehicle to identify road hazards and share critical road intelligence with other vehicles, enabling proactive driver warnings and safer route decisions.

---

## 📌 Problem Statement

Road hazards such as potholes, waterlogging, sharp curves, and speed breakers often lead to accidents because approaching vehicles receive no prior warning.

Current navigation systems primarily focus on route guidance and traffic information but lack real-time road hazard intelligence.

---

## 💡 Solution

AutoCortex AI creates a shared road memory system where detected hazards are stored, analyzed, and communicated to connected vehicles.

The platform combines:

* Hazard Detection
* Road Memory Storage
* AI Analytics
* Route Risk Prediction
* Connected Vehicle Alerts
* Interactive Dashboard Visualization

---

## 🚀 Key Features

### 1. Hazard Detection Engine

Detects and records road hazards from video input.

Supported hazards:

* Pothole
* Waterlogging
* Sharp Curve
* Speed Breaker

---

### 2. Road Memory System

Stores detected hazards in a structured memory database.

Information stored:

* Hazard Type
* Risk Score
* Severity Level
* Timestamp
* Video Source
* Captured Image

---

### 3. AI Analytics Engine

Analyzes historical hazard records and generates:

* Hazard Frequency Analysis
* Average Risk Score
* High Risk Event Count
* AI Safety Recommendations

---

### 4. Route Prediction Engine

Predicts route danger levels using accumulated hazard memory.

Outputs:

* LOW Risk
* MEDIUM Risk
* HIGH Risk

Includes confidence estimation and route recommendations.

---

### 5. Connected Vehicle Intelligence

Simulates Vehicle-to-Vehicle (V2V) communication.

Vehicle B receives:

* Latest Hazard Information
* Risk Scores
* Safety Recommendations
* Shared Road Intelligence

---

### 6. Interactive Dashboard

Real-time visualization dashboard built using Streamlit.

Features:

* Hazard Statistics
* Route Risk Monitoring
* AI Recommendations
* Hazard Distribution Charts
* Timeline Analytics
* Hazard Gallery
* Connected Vehicle Status

---

## 🏗 System Architecture

Road Video Input

↓

Hazard Detection Engine

↓

Road Memory Storage (events.json)

↓

AI Analytics Engine

↓

Route Risk Prediction

↓

Connected Vehicle Intelligence

↓

Interactive Dashboard

---

## 🛠 Technology Stack

### Programming Language

* Python

### Computer Vision

* OpenCV

### Dashboard

* Streamlit
* Plotly

### Data Handling

* JSON
* Pandas

### Version Control

* Git
* GitHub

---

## 📂 Project Structure

AutoCortexAI/

├── assets/

├── dashboard/

├── data/

├── demo/

├── detection/

├── memory/

├── communication/

├── models/

├── utils/

├── ai_engine.py

├── predictor.py

├── vehicle_b.py

├── requirements.txt

└── README.md

---

## 📊 Sample Workflow

1. Vehicle captures road video.
2. Hazard is identified and recorded.
3. Road memory is updated.
4. AI engine analyzes hazard patterns.
5. Route risk is predicted.
6. Connected vehicles receive warnings.
7. Dashboard updates automatically.

---

## 🌐 Deployment

The AutoCortex Dashboard is deployed using Streamlit Cloud for remote monitoring and visualization.

---

## 🔮 Future Scope

* YOLO-based automatic hazard detection
* GPS-integrated route intelligence
* Real Vehicle-to-Vehicle communication
* Cloud synchronized road memory
* Edge AI deployment on embedded hardware
* Smart city integration
* Real-time traffic intelligence

---

## 🎯 Impact

AutoCortex AI aims to:

* Reduce road accidents
* Improve driver awareness
* Enable proactive hazard warnings
* Support connected transportation ecosystems
* Contribute to safer and smarter roads

---

## 👨‍💻 Developed As

AutoCortex AI Prototype

Edge AI • Connected Vehicles • Predictive Road Safety

Built for innovation, intelligent transportation, and future mobility systems.

## 🌐 Live Demo

🚀 Streamlit Dashboard

[Open AutoCortex AI Dashboard](https://autocortexai-3vvjixkxh8fcmgh2xpfzwv.streamlit.app/)
Prototype (https://mold-crush-86739519.figma.site/)
