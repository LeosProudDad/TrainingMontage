#!/usr/bin/env python3
import ipaddress
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

def expand_input(target):
    ips = []
    if os.path.isfile(target):
        with open(target) as f:
            lines = [line.strip() for line in f if line.strip()]
        for line in lines:
            ips.extend(expand_input(line))
    elif "/" in target:  # CIDR
        ips.extend([str(ip) for ip in ipaddress.ip_network(target, strict=False)])
    elif "-" in target:  # dash range
        match = re.match(r"(\d+\.\d+\.\d+\.)(\d+)-(\d+)", target)
        if not match:
            raise ValueError(f"Invalid range format: {target}")
        base, start, end = match.groups()
        ips.extend([f"{base}{i}" for i in range(int(start), int(end)+1)])
    else:
        ips.append(target)
    return ips

def run_nmap(ip):
    result = subprocess.run(
        ["nmap", "-Pn", "-sV", "-oX", "-", ip],
        capture_output=True, text=True
    )
    return result.stdout

def parse_nmap_xml(xml_output):
    import xml.etree.ElementTree as ET
    services = []
    root = ET.fromstring(xml_output)
    for host in root.findall("host"):
        for port in host.findall(".//port"):
            portid = port.attrib.get("portid")
            service_elem = port.find("service")
            if service_elem is not None:
                name = service_elem.attrib.get("name", "")
                product = service_elem.attrib.get("product", "")
                version = service_elem.attrib.get("version", "")
                services.append({
                    "port": portid,
                    "service": name,
                    "product": product,
                    "version": version
                })
    return services

def run_dirbuster(ip, port):
    temp_file = tempfile.NamedTemporaryFile(delete=False)
    wordlist = "/usr/share/wordlists/dirbuster/directory-list-2.3-medium.txt"
    subprocess.run([
        "dirb", f"http://{ip}:{port}", wordlist, "-o", temp_file.name
    ], stdout=subprocess.DEVNULL)
    with open(temp_file.name) as f:
        return f.read()

def service_specific_enum(ip, service):
    extra = {}
    if service["service"] in ("http", "https"):
        extra["dirbuster"] = run_dirbuster(ip, service["port"])
    # You can extend with more service → tool mappings:
    # if service["service"] == "ftp":
    #     extra["ftp_enum"] = ...
    return extra

def main():
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <IP | range | CIDR | file>")
        sys.exit(1)

    targets = sorted(set(expand_input(sys.argv[1])))

    for ip in targets:
        print(f"[+] Scanning {ip}")
        nmap_xml = run_nmap(ip)
        services = parse_nmap_xml(nmap_xml)
        data = {
            "ip": ip,
            "services": services
        }
        for svc in services:
            extra = service_specific_enum(ip, svc)
            if extra:
                svc.update(extra)

        json_file = Path(f"{ip}.json")
        with open(json_file, "w") as f:
            json.dump(data, f, indent=2)
        print(f"Saved results to {json_file}")

if __name__ == "__main__":
    main()

