
import csv
import matplotlib.pyplot as plt


def load_led_data():
    "Read the LED specification and store them in dictionary"

    led_data={}
    with open("led_datasheet.csv","r") as file:

        reader = csv.DictReader(file)

        for led in reader:
            colour=led["colour"]
            led_data[colour]= led

    return led_data
def calculate_resistor(supply_voltage,total_LED_voltage,current):
    "Calculate the required LED current-limiting resistance"
    resistor=(supply_voltage-total_LED_voltage)/current
    return resistor
def select_E12_resistor(resistor):
    "Select the smallest E12 resistor equal to or above the calculated value"
    standard_resistors_values=[
        100,120,150,180,220,270,330,
        390,470,560,680,820,1000
    ]

    for value in standard_resistors_values:
        if value>=resistor:
            return value
    return None
def calculate_actual_current(supply_voltage,total_LED_voltage,
                             selected_resistor):
    "Calculate the actual current flowing through the LED arrangement"
    actual_current=(supply_voltage-total_LED_voltage)/selected_resistor
    return actual_current
def calculate_resistor_power(actual_current,selected_resistor):
    "Calculate the resistor power of the selected resistor"
    resistor_power = actual_current**2*selected_resistor
    return resistor_power
def main():
    led_data = load_led_data()
    supply_voltages = []
    actual_currents = []
    results = []
    with open("design_requests.csv", "r") as file:
        reader = csv.DictReader(file)
        for design in reader:
            colour = design["colour"]
            if colour not in led_data:
                print(f"UNKNOWN LED COLOUR:{colour}")
                continue
            led = led_data[colour]
            try:
                supply_voltage = float(design["supply_voltage_V"])
                number = int(design["number_in_series"])
            except ValueError:
                print(f"INVALID NUMERICAL DATA:{design}")
                continue
            if number <=0:
                print("INVALID LED NUMBER:Number must be positive.")
                continue
            if supply_voltage <= 0:
                print("INVALID SUPPLY VOLTAGE: Voltage must be positive.")
                continue
            voltage = float(led["forward_voltage_V"])
            total_LED_voltage = number * voltage
            current = float(led["maximum_current_A"])
            if supply_voltage <= total_LED_voltage:
                print(f"SUPPLY VOLTAGE IS TOO LOW FOR THIS LED DESIGN!:{supply_voltage}V is insufficient")
            else:
                resistor = calculate_resistor(supply_voltage, total_LED_voltage, current)
                selected_resistor = select_E12_resistor(resistor)
                actual_current = calculate_actual_current(supply_voltage, total_LED_voltage, selected_resistor)
                resistor_power = calculate_resistor_power(actual_current, selected_resistor)
                if colour=="Red":
                    supply_voltages.append(supply_voltage)
                    actual_currents.append(actual_current)

                results.append([
                    colour,
                    supply_voltage,
                    number,
                    resistor,
                    selected_resistor,
                    actual_current,
                    resistor_power,
                    total_LED_voltage
                ])
        with open("result.csv", "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([
                'colour',
                'supply_voltage_V',
                'number in series',
                'resistor_Ohms',
                'selected_resistor_Ohms',
                'actual_current_A',
                'resistor_power_W',
                'total_LED_voltage_V'
            ])
            writer.writerows(results)

    plt.plot(supply_voltages, actual_currents, marker="o")
    plt.xlabel("Supply voltage(V)")
    plt.ylabel("Actual current(A)")
    plt.title("Red LED :Supply Voltage vs Actual Current")
    plt.grid(True)
    plt.show()
if __name__ =="__main__":
    main()