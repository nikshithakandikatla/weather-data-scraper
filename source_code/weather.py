import requests
import pandas as pd
import matplotlib.pyplot as plt

# Your API Key
api_key = "441c7427086c227e11b00e3de5e36faa"

# List of Cities
cities = [
    "Chennai",
    "Hyderabad",
    "Delhi",
    "Mumbai",
    "Bangalore"
]

# Empty Lists
temperature_list = []
humidity_list = []
weather_conditions = []

print("Fetching Weather Data...")
print("--------------------------------")

# Fetch Weather Data
for city in cities:

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

    response = requests.get(url)

    data = response.json()

    print(data)

    # Check if API returned valid data
    if "main" in data:

        temperature = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        weather = data["weather"][0]["description"]

    else:
        print("Error fetching data")
        print(data)
        continue

    # Store Data
    temperature_list.append(temperature)
    humidity_list.append(humidity)
    weather_conditions.append(weather)

    # Print Output
    print(f"City: {city}")
    print(f"Temperature: {temperature} °C")
    print(f"Humidity: {humidity}%")
    print(f"Condition: {weather}")
    print("--------------------------------")

# Create DataFrame
weather_data = pd.DataFrame({
    "Temperature": temperature_list,
    "Humidity": humidity_list,
    "Condition": weather_conditions
})

weather_data["City"] = cities[:len(weather_data)]

# Save CSV File
weather_data.to_csv("../dataset/weather_data.csv", index=False)

print("CSV File Saved Successfully")

# -----------------------------
# Temperature Bar Graph
# -----------------------------

plt.figure(figsize=(10, 5))

plt.bar(cities, temperature_list)

plt.title("Temperature Analysis of Cities")
plt.xlabel("Cities")
plt.ylabel("Temperature (°C)")

plt.savefig("../outputs/temperature_graph.png")

print("Temperature Graph Saved")

# -----------------------------
# Humidity Pie Chart
# -----------------------------

plt.figure(figsize=(8, 8))

plt.pie(
    humidity_list,
    labels=cities,
    autopct='%1.1f%%'
)

plt.title("Humidity Distribution")

plt.savefig("../outputs/humidity_chart.png")

print("Humidity Chart Saved")

# -----------------------------
# Temperature Trend Line Graph
# -----------------------------

plt.figure(figsize=(10, 5))

plt.plot(cities, temperature_list, marker='o')

plt.title("Temperature Trend")
plt.xlabel("Cities")
plt.ylabel("Temperature")

plt.savefig("../outputs/temperature_trend.png")

print("Line Graph Saved")

print("--------------------------------")
print("Weather Analysis Completed Successfully")