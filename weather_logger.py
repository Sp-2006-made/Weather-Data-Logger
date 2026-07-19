import csv
import random
import time
from datetime import datetime


# File where weather data will be stored
FILE_NAME = "weather_data.csv"


# Create CSV file with headers
with open(FILE_NAME, "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "Timestamp",
        "Temperature (°C)",
        "Humidity (%)",
        "Pressure (hPa)"
    ])


# Simulated sensor data generator

def read_sensors():

    temperature = round(random.uniform(25, 35), 2)

    humidity = round(random.uniform(40, 80), 2)

    pressure = round(random.uniform(1000, 1020), 2)

    return temperature, humidity, pressure



# Data logging function

def log_data():

    temperature, humidity, pressure = read_sensors()

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")


    with open(FILE_NAME, "a", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            timestamp,
            temperature,
            humidity,
            pressure
        ])


    print("-------------------------")
    print("Weather Data Logged")
    print("-------------------------")
    print("Time:", timestamp)
    print("Temperature:", temperature, "°C")
    print("Humidity:", humidity, "%")
    print("Pressure:", pressure, "hPa")



# Logger running

while True:

    log_data()

    time.sleep(5)