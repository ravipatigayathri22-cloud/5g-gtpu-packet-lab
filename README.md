# 5G User Plane (GTP-U) Packet Lab

A hands-on project to build, encapsulate, and inspect a 5G **GTP-U (GPRS Tunneling Protocol - User Plane)** packet using **Python (Scapy)** and **Wireshark**.

## Packet Structure
`Outer IP (gNodeB → UPF)` / `UDP (Port 2152)` / `GTP-U (TEID: 1001)` / `Inner IP (UE → Internet)` / `TCP (Port 80)` / `HTTP GET Payload`

## Key Learnings
- Encapsulating user-plane traffic between **gNodeB** (`192.168.10.1`) and **UPF** (`192.168.20.1`) over UDP port `2152`.
- Identifying a UE session using **TEID** (`1001` / `0x000003e9`).
- **Debugging lesson:** Fixed a Wireshark `[Malformed Packet: IPv6 Hop-by-Hop]` error caused by missing the `TCP` layer inside the inner IP header (which defaulted the IP protocol field to `0`). Adding `TCP` enabled clean `GTP/HTTP` decoding.

## How to Run
```bash
pip install scapy
python gtpu_packet.py
