import os
from scapy.all import rdpcap, IP, Raw
from scapy.contrib.gtp import GTP_U_Header

# Load the multi-user pcap file we created earlier
pcap_path = os.path.join(os.path.expanduser("~"), "Downloads", "5g_multi_user.pcap")
packets = rdpcap(pcap_path)

print(f"Loaded {len(packets)} packets from {pcap_path}\n")

for i, pkt in enumerate(packets, start=1):
    # Check if this packet has a GTP-U header
    if pkt.haslayer(GTP_U_Header):
        teid = pkt[GTP_U_Header].teid
        
        # Everything inside GTP_U_Header is the original user packet (decapsulated)
        inner_pkt = pkt[GTP_U_Header].payload
        
        print(f"--- Packet {i} (UPF Decapsulation) ---")
        print(f"Outer Tunnel : {pkt[IP].src} -> {pkt[IP].dst}")
        print(f"Session TEID : {teid}")
        
        if inner_pkt.haslayer(IP):
            print(f"Inner IP     : {inner_pkt[IP].src} -> {inner_pkt[IP].dst}")
            
        if inner_pkt.haslayer(Raw):
            http_data = inner_pkt[Raw].load.decode(errors="ignore").splitlines()[0]
            print(f"App Payload  : {http_data}")
        print()
