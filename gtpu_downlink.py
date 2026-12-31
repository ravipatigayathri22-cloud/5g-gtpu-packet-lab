import os
from scapy.all import IP, UDP, TCP, Raw, wrpcap
from scapy.contrib.gtp import GTP_U_Header

# Outer tunnel: UPF -> gNodeB
outer_ip = IP(src="192.168.20.1", dst="192.168.10.1")
outer_udp = UDP(sport=2152, dport=2152)

# GTP-U Header for Phone A (TEID 1001)
gtp_header = GTP_U_Header(teid=1001)

# Inner packet: YouTube -> Phone A
inner_ip = IP(src="8.8.8.8", dst="10.56.15.10")
inner_tcp = TCP(sport=80, dport=50001, flags="PA")
payload = Raw(load="HTTP/1.1 200 OK\r\nContent-Type: text/plain\r\n\r\nVideo chunk delivered!")

# Encapsulate all layers
packet = outer_ip / outer_udp / gtp_header / inner_ip / inner_tcp / payload

# Save to Downloads folder
pcap_path = os.path.join(os.path.expanduser("~"), "Downloads", "5g_downlink.pcap")
wrpcap(pcap_path, [packet])
print(f"Saved downlink packet to: {pcap_path}")
