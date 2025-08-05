import pyshark
from firewall.engine import FirewallEngine

class PacketSniffer:
    def __init__(self, firewall: FirewallEngine):
        self.firewall = firewall
        self.interface = 'Ethernet'  # Change as needed for your system

    def sniff_packets(self):
        capture = pyshark.LiveCapture(interface=self.interface)
        for packet in capture.sniff_continuously():
            verdict = self.firewall.inspect(packet)
            yield packet, verdict
