LED CURRENT-LIMITING RESISTOR DESIGNER

Student Name: Odiwuor Oscar Kitoy      
Registration Number: FEE3/7300/2026
Course: FEE 3131 – Programming
Project: MP017 – LED Current-Limiting Resistor Designer
Lecturer: Dr. Davies Rene Segera
Department: Electrical and Information Engineering
University: University of Nairobi

1. Project Description

This Python program calculates suitable current-limiting resistor values for LED designs using LED specifications and user design requests stored in CSV files.

It calculates the required resistance, selects an available standard resistor value, determines the actual LED current and calculates the resistor power dissipation.

The program also rejects invalid designs where the supply voltage is insufficient.

2. Requirements

- Python 3
- Matplotlib

3. Project Files

- "main.py" – Main Python program.
- "led_datasheet.csv" – LED specification data.
- "design_requests.csv" – LED design requests.
- "result.csv" – Calculated design results.
- "supply_current_graph.png" – Generated graph.
- "requirements.txt" – Required Python libraries.

4. How to Run

1. Install Python 3.

2. Install the required library using:
   
   "pip install -r requirements.txt"

3. Open the project folder in PyCharm or another Python editor.

4. Run "main.py".

5. Expected Outputs

After running the program, it generates:

- A CSV file containing valid LED design calculations.
- A graph showing the relationship between supply voltage and actual LED current.

Note: Ensure the input CSV files are in the same project folder as "main.py".
