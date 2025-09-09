import os
import re
import subprocess
from concurrent.futures import ThreadPoolExecutor

# Function to ping each IP in the subnet
def ping(ip):
    subprocess.run(["ping", "-n", "1", "-w", "100", ip], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

# Ping all IPs in your /24 subnet to populate ARP cache
def scan_subnet(base_ip="192.168.121.", start=1, end=254):
    with ThreadPoolExecutor(max_workers=100) as executor:
        for i in range(start, end + 1):
            executor.submit(ping, f"{base_ip}{i}")

# Read and parse ARP cache for active devices
def get_connected_devices():
    output = os.popen("arp -a").read()
    devices = re.findall(r"(\d+\.\d+\.\d+\.\d+)\s+([a-fA-F0-9\-]+)\s+dynamic", output)
    return devices

# Main logic
print("🔄 Pinging all devices on 192.168.121.0/24...")
scan_subnet("192.168.121.")  # Your subnet

print("\n📋 Fetching connected devices from ARP table...\n")
devices = get_connected_devices()

# Output
print(f"✅ Total Connected Devices Detected: {len(devices)}\n")
for i, (ip, mac) in enumerate(devices, start=1):
    print(f"{i}. IP: {ip}\tMAC: {mac}")

