"""AquaNexus command-line pond monitoring application."""
import csv
import os
from datetime import date
from water_quality import check_water_quality

DATA_FILE = "farm_records.csv"

def save_record(record):
    file_exists = os.path.exists(DATA_FILE)
    with open(DATA_FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=record.keys())
        if not file_exists:
            writer.writeheader()
        writer.writerow(record)

def main():
    print("\n=== AquaNexus: Prawn Farm Monitoring ===")
    pond_id = input("Enter pond ID: ").strip()
    if not pond_id:
        pond_id = "Pond-1"

    try:
        temperature = float(input("Water temperature (°C): "))
        ph = float(input("Water pH: "))
        oxygen = float(input("Dissolved oxygen (mg/L): "))
        ammonia = float(input("Ammonia (mg/L): "))
    except ValueError:
        print("Please enter valid numbers for water-quality readings.")
        return

    record = {
        "date": date.today().isoformat(),
        "pond_id": pond_id,
        "temperature_c": temperature,
        "ph": ph,
        "dissolved_oxygen_mg_l": oxygen,
        "ammonia_mg_l": ammonia,
    }

    print("\n--- Monitoring alerts ---")
    for alert in check_water_quality(temperature, ph, oxygen, ammonia):
        print("-", alert)

    save_record(record)
    print(f"\nReading saved to {DATA_FILE}")

if __name__ == "__main__":
    main()
