# Practical 10: Isolated Forensic Lab VM Setup (Kali Linux on VirtualBox / VMware)

## Aim
Install and configure Kali Linux inside an isolated virtual machine (Oracle VirtualBox or VMware Workstation) for conducting authorized forensic analysis safely.

## Course Outcome
CO4 - Identify various types of cyber attacks.

## Prerequisites
- Host machine with 8 GB+ RAM and hardware virtualization (Intel VT-x / AMD-V) enabled in BIOS
- Oracle VirtualBox or VMware Workstation Player
- Official Kali Linux ISO or pre-built VM image from `https://www.kali.org/get-kali/` (verify SHA-256 checksum before importing)

## Installation and Isolation Steps
1. Verify the downloaded Kali image checksum:
```powershell
Get-FileHash .\kali-linux-virtualbox-amd64.7z -Algorithm SHA256
```
2. Open **VirtualBox** and click **Machine > Add** (for pre-built `.vbox`) or **New** (for ISO installation).
3. Allocate **2 CPU cores**, **4096 MB RAM**, and **40 GB** dynamically allocated virtual disk.
4. Under **Settings > Network**, configure **Host-Only Adapter** or **Internal Network** for isolated lab exercises so traffic never leaves the lab subnet.
5. Disable bidirectional clipboard and drag-and-drop when analyzing untrusted forensic artifacts.
6. Boot the VM, change the default password immediately (`passwd`), update packages (`sudo apt update && sudo apt upgrade`), and take a clean **Baseline Snapshot** (`Snapshots > Take`).
