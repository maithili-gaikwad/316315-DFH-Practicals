# Practical 13: Network Traffic Forensic Analysis (Wireshark)

## Aim
Capture and analyze network packets to inspect the TCP three-way handshake (`SYN`, `SYN-ACK`, `ACK`) and examine unencrypted application protocols (HTTP, FTP) for forensic evidence.

## Course Outcome
CO5 - Apply Tools and Techniques for Ethical Hacking and Network Forensics.

## Wireshark Workflow
1. Install **Wireshark** (with Npcap on Windows) and select the active lab network interface.
2. Start capture and open a local HTTP test page to generate traffic.
3. Apply display filters:
   - `tcp.flags.syn == 1` — view TCP handshake initiation packets.
   - `tcp.stream eq 0` — follow a complete TCP session.
   - `http` or `ftp` — inspect unencrypted application-layer requests and responses.
4. Save the capture as `.pcapng` and hash it for evidence preservation.

## Packet Log Analyzer Execution
```bash
python analyze_handshake.py
```
