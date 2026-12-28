
import requests
import sqlite3


class WeatherDatabase:
    def __init__(self):
        self.connection = sqlite3.connect("weather.db")
        self.cursor = self.connection.cursor()

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS weather (
                date_time TEXT,
                temperature REAL
            )
        """)

        self.connection.commit()

    def get_weather(self):
        url = "https://api.open-meteo.com/v1/forecast"

        params = {
            "latitude": 40.4093,
            "longitude": 49.8671,
            "current": "temperature_2m",
            "timezone": "Asia/Baku"
        }

        response = requests.get(url, params=params)
        response.raise_for_status()

        data = response.json()

        date_time = data["current"]["time"]
        temperature = data["current"]["temperature_2m"]

        return date_time, temperature

    def save_weather(self, date_time, temperature):
        self.cursor.execute(
            "INSERT INTO weather VALUES (?, ?)",
            (date_time, temperature)
        )

        self.connection.commit()

    def show_data(self):
        self.cursor.execute("SELECT * FROM weather")

        for row in self.cursor.fetchall():
            print(row)

    def close(self):
        self.connection.close()


db = WeatherDatabase()

try:
    date_time, temperature = db.get_weather()

    print("Дата и время:", date_time)
    print("Температура:", temperature, "°C")

    db.save_weather(date_time, temperature)

    print("\nДанные успешно добавлены в базу данных!")

    print("\nСодержимое базы данных:")
    db.show_data()

except requests.RequestException as error:
    print("Ошибка получения погоды:", error)

finally:
    db.close()
