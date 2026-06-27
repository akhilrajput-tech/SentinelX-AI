import socket
import whois
import requests

def run_recon(target):

    try:
        ip = socket.gethostbyname(target)
    except:
        ip = "Unknown"

    try:
        domain_info = whois.whois(target)
    except:
        domain_info = {}

    try:
        headers = requests.get(f"http://{target}", timeout=5).headers
    except:
        headers = {}

    return {
        "target_ip": ip,
        "whois": str(domain_info),
        "headers": dict(headers)
    }
