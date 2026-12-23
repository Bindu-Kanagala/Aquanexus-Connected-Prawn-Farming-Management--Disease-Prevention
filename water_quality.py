"""Simple rule-based water quality checks for the AquaNexus demo."""

def check_water_quality(temperature, ph, dissolved_oxygen, ammonia):
    alerts = []

    if temperature < 26 or temperature > 32:
        alerts.append("Temperature is outside the demo reference range (26–32 °C).")
    if ph < 7.5 or ph > 8.5:
        alerts.append("pH is outside the demo reference range (7.5–8.5).")
    if dissolved_oxygen < 5:
        alerts.append("Dissolved oxygen is low (below 5 mg/L).")
    if ammonia > 0.1:
        alerts.append("Ammonia is high (above 0.1 mg/L).")

    if not alerts:
        alerts.append("No alerts from these simple checks. Continue regular monitoring.")

    return alerts
