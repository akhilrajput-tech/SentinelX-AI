import nmap

def run_port_scan(target):

    scanner = nmap.PortScanner()

    scanner.scan(target, '1-1000')

    results = []

    for host in scanner.all_hosts():

        for proto in scanner[host].all_protocols():

            ports = scanner[host][proto].keys()

            for port in ports:

                results.append({
                    "port": port,
                    "state": scanner[host][proto][port]['state'],
                    "service": scanner[host][proto][port]['name']
                })

    return results
