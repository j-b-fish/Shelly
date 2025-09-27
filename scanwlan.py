import os

def scan_wlan_network():
    """
    Scans the WLAN Network (192.168.1.0/24) and lists all IPs found using ICMP (ping).
    """
    network_prefix = "192.168.1."
    ips = []

    for i in range(1, 255):  # Iterate through possible host addresses
        ip = f"{network_prefix}{i}"
        response = os.system(f"ping -c 1 -W 1 {ip} > /dev/null 2>&1")
        if response == 0:  # If ping is successful
            ips.append(ip)

    return ips

# Example usage:
print(scan_wlan_network())
