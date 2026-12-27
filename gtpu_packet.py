import os
from scapy.all import IP, UDP, TCP, Raw, wrpcap
from scapy.contrib.gtp import GTP_U_Header

# Build the 5G GTP-U packet (Outer IP -> UDP -> GTP-U -> Inner IP -> TCP -> HTTP Payload)
outer_ip = IP(src="192.168.10.1", dst="192.168.20.1")     # gNodeB -> UPF
outer_udp = UDP(sport=2152, dport=2152)                   # Standard GTP-U port
gtp_header = GTP_U_Header(teid=1001)                      # Tunnel Endpoint ID
inner_ip = IP(src="10.56.15.10", dst="8.8.8.8")           # UE -> Internet
inner_tcp = TCP(sport=50000, dport=80, flags="PA")        # HTTP traffic over TCP port 80
payload = Raw(load="GET /youtube/cid_episode HTTP/1.1\r\nHost: youtube.com\r\n\r\n")

gtpu_packet = outer_ip / outer_udp / gtp_header / inner_ip / inner_tcp / payload

save_path = os.path.join(os.path.expanduser("~"), "Downloads", "5g_user_plane_sample.pcap")
wrpcap(save_path, [gtpu_packet])

print(f"Saved successfully to: {save_path}")
