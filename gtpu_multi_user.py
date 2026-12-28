import os
from scapy.all import IP, UDP, TCP, Raw, wrpcap
from scapy.contrib.gtp import GTP_U_Header

# Shared 5G transport tunnel (gNodeB -> UPF)
outer_ip = IP(src="192.168.10.1", dst="192.168.20.1")
outer_udp = UDP(sport=2152, dport=2152)

# User 1: Phone A -> YouTube (TEID 1001)
pkt_user1 = (
    outer_ip / outer_udp /
    GTP_U_Header(teid=1001) /
    IP(src="10.56.15.10", dst="8.8.8.8") /
    TCP(sport=50001, dport=80, flags="PA") /
    Raw(load="GET /youtube/cid_episode HTTP/1.1\r\nHost: youtube.com\r\n\r\n")
)

# User 2: Phone B -> Instagram (TEID 1002)
pkt_user2 = (
    outer_ip / outer_udp /
    GTP_U_Header(teid=1002) /
    IP(src="10.56.15.11", dst="157.240.22.174") /
    TCP(sport=50002, dport=80, flags="PA") /
    Raw(load="GET /reels/trending HTTP/1.1\r\nHost: instagram.com\r\n\r\n")
)

# Save both packets into one .pcap file
save_path = os.path.join(os.path.expanduser("~"), "Downloads", "5g_multi_user.pcap")
wrpcap(save_path, [pkt_user1, pkt_user2])

print(f"Saved 2 user packets to: {save_path}")
