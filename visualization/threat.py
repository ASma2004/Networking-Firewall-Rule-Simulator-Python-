import matplotlib.pyplot as plt

class ThreatVisualizer:
    def visualize_threat(self, packet):
        # Simple visualization: plot blocked packet info
        plt.figure(figsize=(6, 2))
        plt.title('Blocked Packet')
        plt.bar(['Source', 'Destination'], [1, 1], color=['red', 'black'])
        plt.text(0, 1, str(getattr(packet, 'src', 'N/A')))
        plt.text(1, 1, str(getattr(packet, 'dst', 'N/A')))
        plt.show()
