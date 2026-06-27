def calculate_risk(vulnerabilities):

    score = 0

    for vuln in vulnerabilities:

        if vuln["severity"] == "Critical":
            score += 10

        elif vuln["severity"] == "High":
            score += 7

        elif vuln["severity"] == "Medium":
            score += 4

        else:
            score += 1

    if score >= 15:
        return "Critical"

    elif score >= 8:
        return "High"

    elif score >= 4:
        return "Medium"

    return "Low"
