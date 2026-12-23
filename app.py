import csv
from water_quality import check_water_quality

print("================================")
print(" AQUANEXUS SYSTEM")
print(" Prawn Farming Management")
print("================================")

with open("sample_data.csv", "r") as file:

    reader = csv.DictReader(file)

    for row in reader:

        print("\nFarm ID:", row["Farm_ID"])

        ph = float(row["pH"])
        temperature = float(row["Temperature"])
        oxygen = float(row["Oxygen"])
        salinity = float(row["Salinity"])

        print("pH Level:", ph)
        print("Temperature:", temperature)
        print("Oxygen:", oxygen)
        print("Salinity:", salinity)

        result = check_water_quality(
            ph, temperature, oxygen, salinity
        )

        print(result)
        print("--------------------------------")
