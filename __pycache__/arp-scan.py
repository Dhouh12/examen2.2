import sys
import ipaddress
from scapy.all import ARP, Ether, srp

if len(sys.argv) != 2:
    print("Usage: python3 arp_scan.py 192.168.1.0/24")
    sys.exit(1)

network = sys.argv[1]

try:
    net = ipaddress.ip_network(network, strict=False)
except ValueError:
    print("Invalid network")
    sys.exit(1)

print("IP Address        MAC Address")
print("---------------------------------------")

count = 0

for ip in net.hosts():
    arp_request = ARP(pdst=str(ip))
    broadcast = Ether(dst="ff:ff:ff:ff:ff:ff")

    packet = broadcast / arp_request
    answered, _ = srp(packet, timeout=1, verbose=False)

    if answered:
        mac = answered[0][1].hwsrc
        print(f"{ip}    {mac}")
        count += 1

print("---------------------------------------")
print(f"Total hosts found: {count}")