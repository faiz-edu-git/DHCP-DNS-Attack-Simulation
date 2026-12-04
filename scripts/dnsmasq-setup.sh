#!/bin/bash
# Run on the test DNS VM to set up baseline resolution
sudo apt update && sudo apt install -y dnsmasq
sudo tee -a /etc/dnsmasq.conf <<EOF
listen-address=127.0.0.1,<ubuntu-vm-ip>
address=/testsite.local/192.168.56.50
no-resolv
EOF
sudo systemctl restart dnsmasq
sudo systemctl enable dnsmasq
