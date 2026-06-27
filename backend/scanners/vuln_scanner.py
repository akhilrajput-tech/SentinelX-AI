def run_vulnerability_scan(target):

    vulnerabilities = []

    vulnerabilities.append({
        "name": "Potential SQL Injection",
        "severity": "High",
        "endpoint": f"http://{target}/login"
    })

    vulnerabilities.append({
        "name": "Missing Security Headers",
        "severity": "Medium",
        "endpoint": f"http://{target}"
    })

    return vulnerabilities
