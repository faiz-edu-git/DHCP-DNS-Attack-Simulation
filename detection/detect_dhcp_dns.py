#!/usr/bin/env python3
import sys
from scapy.all import rdpcap, DHCP, DNS, IP

def analyze(pcap_path, legit_dns="192.168.10.1", test_domain="test.lab"):
    packets = rdpcap(pcap_path)
    dhcp_discovers = []
    non_legit_dns = []
    for p in packets:
        if DHCP in p:
            for opt in p[DHCP].options:
                if isinstance(opt, tuple) and opt[0] == "message-type" and opt[1] == 1:
                    dhcp_discovers.append(p.src)
        if DNS in p and p[DNS].qr == 1 and p[DNS].qd is not None:
            qname = p[DNS].qd.qname.decode(errors="ignore").rstrip(".")
            if qname == test_domain and IP in p and p[IP].src != legit_dns:
                non_legit_dns.append(p[IP].src)
    print(f"DHCP Discovers: {len(dhcp_discovers)}")
    print(f"Unique MACs: {len(set(dhcp_discovers))}")
    print(f"Non-legit DNS responses: {len(non_legit_dns)}")

if __name__ == "__main__":
    analyze(sys.argv[1])
