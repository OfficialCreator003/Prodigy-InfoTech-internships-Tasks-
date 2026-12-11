"""
Task-05: Network Packet Analyzer
Captures live network packets and displays key details (source/destination
IP, protocol, and payload summary) using Scapy.

IMPORTANT / ETHICAL USE NOTICE:
Only run this tool on networks and devices you own or have explicit written
permission to monitor. Capturing traffic on networks you do not control or
have authorization for may be illegal in your jurisdiction. This script is
intended for learning about networking and for authorized security testing
only.

Requirements:
    pip install scapy
    Must typically be run with elevated/administrator privileges to capture
    packets (e.g. 'sudo python3 packet_analyzer.py' on Linux/macOS).
"""

from scapy.all import sniff, IP, TCP, UDP, ICMP, Raw


def process_packet(packet):
    if IP in packet:
        ip_layer = packet[IP]
        src_ip = ip_layer.src
        dst_ip = ip_layer.dst

        if TCP in packet:
            proto = "TCP"
            sport, dport = packet[TCP].sport, packet[TCP].dport
            port_info = f"{sport} -> {dport}"
        elif UDP in packet:
            proto = "UDP"
            sport, dport = packet[UDP].sport, packet[UDP].dport
            port_info = f"{sport} -> {dport}"
        elif ICMP in packet:
            proto = "ICMP"
            port_info = "N/A"
        else:
            proto = "OTHER"
            port_info = "N/A"

        print(f"[{proto}] {src_ip} -> {dst_ip} | Ports: {port_info}")

        if Raw in packet:
            payload = bytes(packet[Raw].load)
            preview = payload[:60]
            print(f"    Payload preview: {preview}")


def main():
    print("=== Network Packet Analyzer ===")
    print("Only use on networks/devices you own or are authorized to monitor.\n")

    count_input = input("Number of packets to capture (blank = unlimited until Ctrl+C): ").strip()
    count = int(count_input) if count_input else 0

    iface = input("Network interface (blank = default): ").strip() or None

    print("\nStarting capture... (Ctrl+C to stop)\n")
    try:
        sniff(prn=process_packet, count=count, iface=iface, store=False)
    except PermissionError:
        print("Permission denied. Try running this script with elevated privileges (e.g. sudo).")
    except KeyboardInterrupt:
        print("\nCapture stopped by user.")


if __name__ == "__main__":
    main()
