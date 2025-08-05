from scapy.all import IP, TCP, UDP

class PacketParser:
    def parse(self, packet):
        parsed = {}
        if IP in packet:
            parsed['src'] = packet[IP].src
            parsed['dst'] = packet[IP].dst
            if TCP in packet:
                parsed['protocol'] = 'TCP'
                parsed['sport'] = packet[TCP].sport
                parsed['dport'] = packet[TCP].dport
            elif UDP in packet:
                parsed['protocol'] = 'UDP'
                parsed['sport'] = packet[UDP].sport
                parsed['dport'] = packet[UDP].dport
            # Simulate TLS/IPsec detection
            parsed['tls'] = hasattr(packet, 'TLS')
            parsed['tls_valid'] = getattr(packet, 'tls_valid', True)
            parsed['ipsec'] = hasattr(packet, 'IPsec')
            parsed['ipsec_valid'] = getattr(packet, 'ipsec_valid', True)
        return parsed
