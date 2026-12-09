## LED Current-Limiting Resistor Designer

A Python-based engineering project that calculates suitable current-limiting resistor values for LED arrangements.

## Project Overview

The LED Current-Limiting Resistor Designer is a software-based tool developed to demonstrate how Python programming can be applied to basic electrical engineering calculations.

The program reads LED specifications and design requests from CSV files. It calculates the required resistance, selects an available standard resistor value, determines the actual LED current and calculates resistor power dissipation.

It also checks whether the supply voltage is sufficient for the requested LED arrangement.

## Features

- Reads LED specifications from a CSV file.
- Reads LED design requests from a CSV file.
- Calculates the required current-limiting resistance.
- Selects an available standard resistor value.
- Calculates actual LED current.
- Calculates resistor power dissipation.
- Rejects design requests with insufficient supply voltage.
- Saves calculated results in a CSV file.
- Generates a graph of supply voltage against actual LED current.

## Technologies Used

- Python
- CSV file handling
- Matplotlib
- PyCharm

## Project Files

| File | Description |
|---|---|
| `main.py` | Main Python program |
| `led_datasheet.csv` | LED specification data |
| `design_requests.csv` | LED design input data |
| `result.csv` | Calculated output results |
| `requirements.txt` | External Python dependencies |

## Installation

1. Install Python.
2. Download or clone this repository.
3. Open the project folder in your Python editor.
4. Install the required library:

```bash
pip install -r requirements.txt
```

## Running the Program

Run the main Python file:

```bash
python main.py
```

The program reads the input CSV files, performs the calculations and saves the results in `result.csv`.

It also generates a graph named `supply_current_graph.png`.

## Engineering Application

Current-limiting resistors are important in LED circuit design because they help control the current flowing through an LED.

This project demonstrates how component specifications, resistor calculations and programming can be combined to support preliminary engineering design decisions.

## Limitations

This project is a software-based calculation and simulation tool. It uses illustrative LED specification data and assumes ideal operating conditions. It does not include physical hardware construction or testing.

The selected resistor values are limited to the values provided in the program.

## Project Information

- **Course:** FEE 3131 – Programming
- **Project ID:** MP017
- **Project:** LED Current-Limiting Resistor Designer
- **Institution:** University of Nairobi

