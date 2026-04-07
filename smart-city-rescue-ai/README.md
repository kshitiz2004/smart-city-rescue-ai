# Smart City Rescue AI 🚀
**Agentic AI • RL • CSP • Adversarial**

Smart City Rescue System using Agentic AI with Reinforcement Learning, Constraint Satisfaction and Adversarial Search on Real-Time Map Data.

✦ **AI-Powered Dispatch**
✦ **Live Fleet Monitoring**
✦ **Multi-Agency Command (Medical • Fire • Police)**

---

---

## 🌟 Key Features

### 1. Cinematic Command Center (UI/UX)
- **Glassmorphic Design**: A premium, high-density dashboard for both operators and administrators.
- **Animated Dashboards**: Real-time visual feedback with hardware-accelerated mesh backgrounds.
- **Interactive Mapping**: Leaflet.js integration with custom dark-mode styling and live routing.

### 2. Intelligent AI Dispatch (The "Brain")
- **Reinforcement Learning (RL)**: Optimizes hospital selection based on historical performance and current system load.
- **Constraint Satisfaction (CSP)**: Ensures emergency assignments respect hospital capacity, specialty requirements, and proximity.
- **Adversarial Search**: Evaluates multiple dispatch scenarios to select the most robust rescue path.
- **Specialty Weighting**: Automatically prioritizes specialized facilities (e.g., Burn Units, Cardiac ICUs) based on emergency type.

### 3. Mission-Critical Operations
- **Live Fleet Tracking**: Real-time ambulance movement along OSRM-optimized routes.
- **Smart Bed Management**: Automated tracking of hospital occupancy levels with load balancing.
- **Persistent Audit Logs**: Detailed history of every emergency dispatch city-wide.
- **Multi-Channel Alerts**: 
  - **Native Browser Push**: Instant alerts for new incidents.
  - **Brevo Email Alerts**: Guaranteed communication for high-priority dispatch events.

---

## 🛠️ Technology Stack
- **Frontend**: Vanilla CSS (Glassmorphism), HTML5, Leaflet.js (Interactive Maps).
- **Backend**: Python Flask, SQLite3.
- **Services**: Brevo API (Email), OpenStreetMap (Geocoding), OSRM (Routing).
- **AI Core**: Custom implementations of RL, CSP, and Adversarial Choice algorithms.

---

## 🚀 Quick Start

### 1. Prerequisites
Ensure you have Python 3.8+ installed.

### 2. Installation
```bash
# Clone the repository
git clone <repository-url>
cd smart-city-rescue-ai

# Install dependencies
pip install -r requirements.txt
```

### 3. Configuration
Open `app.py` and configure your **Brevo API Key** and **Admin Email** for notifications:
```python
BREVO_API_KEY = "your-api-key-here"
ADMIN_EMAIL = "your-admin-email@example.com"
```

### 4. Run the Platform
```bash
python app.py
```
Access the Command Center at: `http://localhost:5000`

---

## 📖 Operational Guide

### For Operators (User Dashboard)
1. **Select Incident Type**: Choose the emergency category (Cardiac, Trauma, etc.).
2. **Dispatch**: Click anywhere on the map to trigger an AI recommendation.
3. **Monitor**: Watch the live ambulance animation and ETA updates.

### For Administrators (Admin Dashboard)
1. **Audit Logs**: Access `/admin` to view the persistent history of all dispatches.
2. **Facility Management**: Approve pending hospital registrations or deploy new ambulance units.
3. **Analytics**: Review live KPIs (Active Hospitals, Fleet Size, City Occupancy).

---

## 📜 Academic Attribution
This project implementation demonstrates the application of **Agentic AI** in a distributed urban environment, utilizing a hybrid model of **Reinforcement Learning**, **Constraint Satisfaction**, and **Adversarial Search** to solve the complex problem of real-time emergency resource allocation.

© 2026 Smart Rescue AI Mission Intelligence