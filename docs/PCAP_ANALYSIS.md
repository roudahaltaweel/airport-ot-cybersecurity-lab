# Packet Capture Analysis (Modbus TCP)

Traffic was captured with tcpdump while an attacker sent Modbus commands through the lab firewall. The capture (modbus_capture.pcap) was analysed with tshark / Wireshark.

## What the capture shows
| Frame | Function code | Modbus operation  | Result                       |
|-------|---------------|-------------------|------------------------------|
| 4     | 1             | Read Coils        | Allowed (monitoring read)    |
| 6     | 1             | Read Coils        | Allowed (monitoring read)    |
| 8     | 5             | Write Single Coil | Unauthorized write attempt   |
| 9     | 5             | Write Single Coil | Exception returned (blocked) |

## Key findings
- The Modbus protocol is fully readable in the capture: function codes, unit IDs, and data appear in clear text. This confirms Modbus TCP has no encryption.
- There are no authentication fields anywhere in the exchange. Any host that can reach the PLC can issue commands. This confirms Modbus TCP has no authentication.
- The unauthorized Write Single Coil (function code 5) was met with a Modbus exception response, because the Modbus firewall blocked it at the protocol level.

## How to reproduce
    sudo tcpdump -i lo -w modbus_capture.pcap port 5020
    tshark -r modbus_capture.pcap -d tcp.port==5020,mbtcp -Y modbus

## Why this matters
Packet analysis confirms, at the wire level, why unauthenticated OT protocols are dangerous: the commands that control a physical process travel with no identity check and no confidentiality. The same capture also proves the protocol-aware firewall blocks the malicious write before it reaches the PLC.
