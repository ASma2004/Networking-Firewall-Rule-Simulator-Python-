class FirewallRule:
    def check(self, packet):
        raise NotImplementedError

class TCPRule(FirewallRule):
    def __init__(self, allowed_ports):
        self.allowed_ports = allowed_ports
    def check(self, packet):
        if packet['protocol'] == 'TCP':
            return packet['dport'] in self.allowed_ports
        return True

class UDPRule(FirewallRule):
    def __init__(self, allowed_ports):
        self.allowed_ports = allowed_ports
    def check(self, packet):
        if packet['protocol'] == 'UDP':
            return packet['dport'] in self.allowed_ports
        return True

class TLSRule(FirewallRule):
    def check(self, packet):
        if packet.get('tls', False):
            return packet.get('tls_valid', False)
        return True

class IPSecRule(FirewallRule):
    def check(self, packet):
        if packet.get('ipsec', False):
            return packet.get('ipsec_valid', False)
        return True
