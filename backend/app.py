from flask import Flask, jsonify, request
from flask_cors import CORS

from scanners.recon import run_recon
from scanners.port_scanner import run_port_scan
from scanners.vuln_scanner import run_vulnerability_scan
from ai_engine.risk_score import calculate_risk

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return jsonify({
        "project": "SentinelX AI",
        "status": "ACTIVE",
        "version": "1.0"
    })

@app.route("/scan", methods=["POST"])
def scan():

    data = request.json
    target = data.get("target")

    recon = run_recon(target)
    ports = run_port_scan(target)
    vulns = run_vulnerability_scan(target)
    risk = calculate_risk(vulns)

    return jsonify({
        "target": target,
        "recon": recon,
        "ports": ports,
        "vulnerabilities": vulns,
        "risk_score": risk
    })

if __name__ == "__main__":
    app.run(debug=True)
