# Networking Firewall Rule Simulator

This project is a Python-based system programming project that simulates a rule-based packet filtering firewall. It emulates firewall inspection for TCP/UDP, performs TLS/IPsec checks, analyzes and blocks malicious traffic, and integrates with Wireshark for packet capture and threat visualization.

## Features
- Rule-based packet filtering (TCP/UDP)
- TLS/IPsec inspection
- Malicious traffic analysis and blocking
- Integration with Wireshark for packet capture and debugging
- Threat visualization

## Technologies
- Python 3
- OOP principles
- Wireshark
- TCP/IP networking

## Usage
1. Install Python 3.10 or later.
2. Install required dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
3. Run the simulator:
   ```powershell
   "C:/Program Files/Python310/python.exe" main.py
   ```
4. Use Wireshark to capture and analyze packets for debugging and visualization.

## Project Structure
- `main.py`: Entry point for the simulator
- `firewall/`: Core firewall logic and rule engine
- `packets/`: Packet parsing and protocol handling
- `capture/`: Wireshark integration and packet capture
- `visualization/`: Threat visualization tools

## License
MIT License
