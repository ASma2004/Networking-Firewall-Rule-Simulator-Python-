from .rules import FirewallRule, TCPRule, UDPRule, TLSRule, IPSecRule
from packets.parser import PacketParser

class FirewallEngine:
    def __init__(self):
        self.rules = [
            TCPRule(allowed_ports=[80, 443]),
            UDPRule(allowed_ports=[53]),
            TLSRule(),
            IPSecRule()
        ]
        self.parser = PacketParser()

    def inspect(self, packet):
        parsed = self.parser.parse(packet)
        for rule in self.rules:
            if not rule.check(parsed):
                return 'BLOCKED'
        return 'ALLOWED'
