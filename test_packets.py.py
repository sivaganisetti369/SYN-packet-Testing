#!/usr/bin/env python3

from scapy.all import *

# Target machine IP (change to your VM IP)
target_ip = "192.168.159.1"

# Ports to simulate a small port scan
ports = range(20, 30)

print("Starting SYN packet test...\n")

for port in ports:
    packet = IP(dst=target_ip) / TCP(dport=port, flags="S")
    
    send(packet, verbose=0)
    
    print("SYN packet sent to port:", port)

print("\nPacket generation completed.")
