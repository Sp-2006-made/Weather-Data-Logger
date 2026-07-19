# Weather Data Logger Simulator

## Overview

The Weather Data Logger Simulator is a Python-based software prototype that simulates an embedded weather monitoring system.

The project demonstrates the process of acquiring environmental data from sensors, processing the readings, adding timestamps, and storing the collected information for future analysis.

The software version simulates sensor readings instead of using physical sensors and stores the generated data in a CSV file. This prototype can later be implemented on embedded platforms such as Arduino or Raspberry Pi with real sensors and storage modules.

---

## Project Objective

The main objective of this project is to design a basic data logging system that can:

- Collect environmental parameters
- Record measurements at regular intervals
- Store data with accurate timestamps
- Maintain a historical record of sensor readings

This project represents the basic working principle of real-world weather monitoring stations and IoT-based data acquisition systems.

---

## System Architecture

```
              Simulated Sensors

                    |
                    |
                    ↓

          Weather Data Acquisition

                    |
                    |
                    ↓

            Timestamp Generation

                    |
                    |
                    ↓

             Data Storage Module

                    |
                    |
                    ↓

              CSV Data File
```

---

## Features

### Sensor Data Simulation

The project simulates the output of common weather monitoring sensors:

- Temperature sensor
- Humidity sensor
- Atmospheric pressure sensor

Random values are generated within realistic ranges to represent sensor readings.

---

### Data Logging

The system automatically records:

- Timestamp
- Temperature value
- Humidity value
- Atmospheric pressure value

The collected data is continuously stored in a CSV file.

---

### Data Storage

The generated weather information is stored locally in:

```
weather_data.csv
```

Example format:

| Timestamp | Temperature | Humidity | Pressure |
|-----------|-------------|----------|----------|
| 2026-07-18 20:30:10 | 29.5 °C | 63 % | 1012 hPa |

This simulates the functionality of storage devices such as SD cards used in embedded data loggers.

---

## Working Principle

The program follows the workflow of a basic embedded data acquisition system:

1. Sensor values are generated through a software simulation.
2. The readings are processed by the data logger.
3. A timestamp is added to each measurement.
4. The collected data is stored in a CSV file.
5. The latest readings are displayed through the terminal.

---

## Technologies Used

### Programming Language

- Python

### Concepts Implemented

- File handling
- CSV data storage
- Data acquisition simulation
- Timestamp management
- Continuous data logging

### Python Libraries Used

- `csv` - For storing sensor data
- `random` - For generating simulated sensor values
- `datetime` - For timestamp generation
- `time` - For periodic data logging

---


---

## How to Run

### Prerequisites

- Python 3.x installed

### Steps

Clone the repository:

```
git clone <repository-link>
```

Navigate to the project directory:

```
cd Weather-Data-Logger
```

Run the program:

```
python weather_logger.py
```

The generated weather readings will be displayed in the terminal and stored automatically in:

```
weather_data.csv
```

---

## Sample Output

Example terminal output:

```
-------------------------
Weather Data Logged
-------------------------

Time: 2026-07-18 20:30:10
Temperature: 29.52 °C
Humidity: 63.4 %
Pressure: 1012.7 hPa
```



---

## Future Hardware Implementation

The software prototype can be converted into a complete embedded weather monitoring system using:

### Hardware Components

- Arduino / Raspberry Pi / ESP32
- Temperature and humidity sensor
- Atmospheric pressure sensor
- SD card module for storage
- Real-time clock module (RTC)

### Hardware Architecture

```
          Weather Sensors

                |
                |
                ↓

        Arduino / Raspberry Pi

                |
                |
                ↓

          SD Card Storage

                |
                |
                ↓

          Weather Database
```

---

## Possible Future Enhancements

- Real sensor interfacing
- Graphical monitoring dashboard
- Cloud data upload using IoT protocols
- WiFi/Bluetooth communication
- Data visualization and analysis
- Real-time clock integration
- Mobile application monitoring

---

## Applications

This type of system can be used in:

- Weather monitoring stations
- Agricultural monitoring systems
- IoT-based environmental monitoring
- Remote data acquisition systems

---

## Author

Sheik Parvezh