import { useState, useEffect } from "react";
import axios from "axios";
import WeatherCard from "./components/WeatherCard";
import "./App.css";

// Initialize state from localStorage
const getStoredWeather = () => {
  const stored = localStorage.getItem("weatherData");
  return stored ? JSON.parse(stored) : null;
};

function App() {
  const [city, setCity] = useState("");
  const [weather, setWeather] = useState(getStoredWeather); // single card now
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  // Update localStorage whenever weather changes
  useEffect(() => {
    if (weather) {
      localStorage.setItem("weatherData", JSON.stringify(weather));
    } else {
      localStorage.removeItem("weatherData");
    }
  }, [weather]);

  const fetchWeather = async (e) => {
    e.preventDefault();
    if (!city) return;

    setError("");
    setLoading(true);

    try {
      const response = await axios.get(`http://127.0.0.1:8000/${city}`);
      setWeather(response.data); // replace previous card
    } catch (err) {
      console.error(err);
      setError("City not found or API error.");
      setWeather(null);
    } finally {
      setLoading(false);
      setCity("");
    }
  };

  return (
    <div className="app-container">
      <h1>🌦️ Weather App</h1>

      <form onSubmit={fetchWeather}>
        <input
          type="text"
          value={city}
          onChange={(e) => setCity(e.target.value)}
          placeholder="Enter city name"
        />
        <button type="submit" disabled={loading}>
          {loading ? "Loading..." : "Search"}
        </button>
      </form>

      {error && <p className="error">{error}</p>}

      {weather && <WeatherCard data={weather} />}
    </div>
  );
}

export default App;

