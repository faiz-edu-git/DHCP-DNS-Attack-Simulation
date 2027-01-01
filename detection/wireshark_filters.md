# Wireshark Detection Filters — Fatima Rafiq (S2024105039)

## Baseline / General
- All DHCP: `udp.port == 67 || udp.port == 68`
- DHCP Discover only: `bootp.type == 1`
- Broadcast Discover: `ip.src == 0.0.0.0 && ip.dst == 255.255.255.255`
- All DNS: `dns`
- DNS responses only: `dns.flags.response == 1`
- DNS test domain: `dns.qry.name == "test.lab"`

## DHCP Starvation Detection
- Filter: `bootp.type == 1`
  - Indicator: Short time mein bohat zyada Discover packets
  - Indicator: Har packet ka Source MAC alag hota hai

## DNS Spoofing Detection
- Filter: `dns.flags.response == 1 && !(ip.src == <LEGIT_DNS_IP>) && dns.qry.name == "test.lab"`
  - Indicator: Koi non-legitimate IP se DNS response aa raha ho
