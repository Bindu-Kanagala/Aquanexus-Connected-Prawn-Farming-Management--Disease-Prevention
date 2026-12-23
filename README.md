# AquaNexus – Connected Prawn Farming Management and Disease Prevention

## Project overview
AquaNexus is a beginner-friendly Python project for recording prawn-farm water quality and pond details. It checks entered values against simple recommended operating ranges and displays warning messages when readings may need attention.

**Important:** This is an educational rule-based monitoring demo. It does not diagnose disease or replace advice from an aquaculture specialist.

## Features
- Record pond ID, date, temperature, pH, dissolved oxygen and ammonia.
- Check water-quality readings and show alerts.
- Save farm readings to a CSV file.
- View previously saved readings.

## Technologies
Python, Pandas, CSV.

## Project files
- `app.py` – main application
- `water_quality.py` – water-quality checks and alert logic
- `sample_data.csv` – example pond readings
- `requirements.txt` – required Python package

## How to run
1. Install Python 3.
2. Open a terminal in this project folder.
3. Install dependencies:
   `pip install -r requirements.txt`
4. Run:
   `python app.py`

Follow the prompts to enter a pond reading. Records are saved in `farm_records.csv`.

## Project contribution
Use only the contribution description that matches your actual work. For a team project, mention the modules you personally worked on.
