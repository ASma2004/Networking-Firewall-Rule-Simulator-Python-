import sys
from firewall.engine import FirewallEngine
from capture.sniffer import PacketSniffer
from visualization.threat import ThreatVisualizer


def main():
    print("Starting Networking Firewall Rule Simulator...")
    firewall = FirewallEngine()
    sniffer = PacketSniffer(firewall)
    visualizer = ThreatVisualizer()

    try:
        for packet, verdict in sniffer.sniff_packets():
            print(f"Packet: {packet.summary()} | Verdict: {verdict}")
            if verdict == 'BLOCKED':
                visualizer.visualize_threat(packet)
    except KeyboardInterrupt:
        print("\nSimulation stopped.")
        sys.exit(0)


if __name__ == "__main__":
    main()
