function WeatherCard({ data }) {
  const { city, temperature, feels_like, humidity, pressure, weather } = data;

  const iconCode = weather[0].icon.replace("n", "d");

  return (
    <div className="weather-card">
      <h2>{city}</h2>
      <img
        src={`https://openweathermap.org/img/wn/${iconCode}@2x.png`}
        alt="weather icon"
      />
      <p>{weather[0].description}</p>
      <p>🌡️ Temperature: {Math.round(temperature)} °C</p>
      <p>🥶 Feels like: {Math.round(feels_like)} °C</p>
      <p>💧 Humidity: {humidity}%</p>
      <p>🧭 Pressure: {pressure} hPa</p>
    </div>
  );
}

export default WeatherCard;

