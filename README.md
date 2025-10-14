# 🌤 Weather App

A simple **FastAPI + React (Vite)** weather application that fetches current weather information from **OpenWeatherMap API**. Users can search for any city and get detailed weather info.

---

## 📦 Features

- Search for weather by city
- Display:
  - Temperature
  - Feels like
  - Humidity
  - Pressure
  - Weather description & icon
- Responsive weather card UI (React)
- Real-time updates with FastAPI backend

---

## 🛠 Requirements

- Python 3.11+
- Node.js 20+
- npm 10+ (or yarn)
- OpenWeatherMap API key

---

## ⚡ Installation

### 1. Clone the repository
git clone https://github.com/albert-dimitrov/WeatherApp.git
cd WeatherApp

### 2. Create Python virtual environment (if needed)
python -m venv venv

### 3. Activate virtual environment (Windows PowerShell)
.\venv\Scripts\activate

### 4. Install backend dependencies
pip install -r requirements.txt

### 5. Create a .env file (replace YOUR_API_KEY)
change OPENWEATHER_API_KEY=YOUR_API_KEY > .env

### 6. Navigate to frontend folder in terminal
cd frontend

### 7. Install frontend dependencies
npm install

### 8. Run both backend and frontend together (requires concurrently)
npm install concurrently --save-dev
npm run dev
