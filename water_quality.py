def check_water_quality(ph, temperature, oxygen, salinity):

    issues = []

    if ph < 7.5 or ph > 8.5:
        issues.append("Check pH level")

    if temperature < 25 or temperature > 32:
        issues.append("Check temperature")

    if oxygen < 5:
        issues.append("Low dissolved oxygen")

    if salinity < 10 or salinity > 25:
        issues.append("Check salinity")

    if len(issues) == 0:
        return "Water Quality: Good"

    return "Warning: " + ", ".join(issues)
