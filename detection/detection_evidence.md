# Detection Evidence — Fatima Rafiq

## 1. Baseline Capture
- File: `captures/baseline.pcapng`
- DHCP Discover count: [pending]
- DNS test.lab result: [pending]

## 2. DHCP Starvation Attack
- File: `captures/dhcp_starvation.pcapng`
- Filter: `bootp.type == 1`
- Discover packet count: [pending]
- Unique source MAC count: [pending]
- Legitimate client lease failure: [pending]
- Screenshot: `detection/screenshots/dhcp_starvation_flood.png`

## 3. DNS Spoofing Attack
- File: `captures/dns_spoofing.pcapng`
- Filter: `dns.flags.response == 1 && !(ip.src == <LEGIT_DNS_IP>) && dns.qry.name == "test.lab"`
- Non-legitimate DNS source IP: [pending]
- Victim nslookup result: [pending]
- Screenshot: `detection/screenshots/dns_spoof_response.png`
