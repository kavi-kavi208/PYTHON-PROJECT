import requests
import sqlite3

# Database connection
connection = sqlite3.connect("weather.db")
cursor = connection.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS weather_history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    city TEXT,
    temperature REAL,
    humidity INTEGER
)
""")

connection.commit()


# Get weather details
def get_weather(city):

    try:
        # Get city coordinates
        geo_url = "https://geocoding-api.open-meteo.com/v1/search"

        geo_response = requests.get(
            geo_url,
            params={"name": city, "count": 1},
            timeout=10
        )

        geo_response.raise_for_status()

        geo_data = geo_response.json()

        if not geo_data.get("results"):
            print("City not found!")
            return

        location = geo_data["results"][0]

        latitude = location["latitude"]
        longitude = location["longitude"]
        city_name = location["name"]

        # Get weather details
        weather_url = "https://api.open-meteo.com/v1/forecast"

        weather_response = requests.get(
            weather_url,
            params={
                "latitude": latitude,
                "longitude": longitude,
                "current": "temperature_2m,relative_humidity_2m"
            },
            timeout=10
        )

        weather_response.raise_for_status()

        weather_data = weather_response.json()

        current = weather_data["current"]

        temperature = current["temperature_2m"]
        humidity = current["relative_humidity_2m"]

        # Display weather
        print("\n----- WEATHER REPORT -----")
        print("City:", city_name)
        print("Temperature:", temperature, "°C")
        print("Humidity:", humidity, "%")

        # Save in database
        cursor.execute(
            """INSERT INTO weather_history
            (city, temperature, humidity)
            VALUES (?, ?, ?)""",
            (city_name, temperature, humidity)
        )

        connection.commit()

        print("Weather saved successfully!")

    except requests.exceptions.RequestException as error:
        print("API Error:", error)


# Main program
city = input("Enter city name: ")

get_weather(city)

# Display history
cursor.execute("SELECT * FROM weather_history")

records = cursor.fetchall()

print("\n----- SEARCH HISTORY -----")

for record in records:
    print(record)

connection.close()