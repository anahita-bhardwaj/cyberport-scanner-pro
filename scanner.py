import socket
import ipaddress
from concurrent.futures import ThreadPoolExecutor

results = []


def get_banner(ip, port):
    try:
        s = socket.socket()
        s.settimeout(1)
        s.connect((ip, port))
        banner = s.recv(1024).decode(errors="ignore").strip()
        s.close()
        return banner
    except:
        return None


def scan_port(ip, port):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5)

        if s.connect_ex((ip, port)) == 0:
            banner = get_banner(ip, port)

            result = {
                "ip": ip,
                "port": port,
                "status": "OPEN",
                "banner": banner if banner else "Unknown"
            }

            print(f"[OPEN] {ip}:{port} | {result['banner']}")
            results.append(result)

        s.close()

    except:
        pass


def scan_host(ip, start_port, end_port):
    print(f"\nScanning {ip}...\n")

    with ThreadPoolExecutor(max_workers=100) as executor:
        for port in range(start_port, end_port + 1):
            executor.submit(scan_port, ip, port)


def scan_subnet(subnet, start_port, end_port):
    print(f"\nScanning subnet {subnet}\n")

    network = ipaddress.ip_network(subnet, strict=False)

    for ip in network.hosts():
        scan_host(str(ip), start_port, end_port)