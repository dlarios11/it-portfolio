# David Larios | Cybersecurity & networking

I’m pursuing a B.S. in Cybersecurity Technology at the University of Maryland Global Campus and seeking a **Summer 2027 internship in cybersecurity, network operations, or IT support**. As a Food & Beverage Expert at Target, I stock shelves, rotate products, check freshness and help guests find items. When our team lead is away, I coordinate 3–8 teammates, assign sections and adjust priorities throughout the shift.

[View my portfolio](https://dlarios11.github.io/it-portfolio/) · [Run the Python check](check_lab.py) · [Inspect the test data](results.csv)

| Project | What I verified |
| --- | --- |
| [Network segmentation](#01-vlan-routing-and-isolation) | Restored connectivity across three VLANs while keeping a fourth isolated. Passed 140/140 Packet Tracer checks. |
| [Switching](#02-trunking-across-two-switches) | Connected student devices across two switches while keeping faculty and management traffic separate. |
| [Windows diagnostics](#03-windows-network-diagnostics) | Identified the active adapter and measured gateway and external connectivity. |
| [Fire TV troubleshooting](#04-fire-tv-launcher-troubleshooting) | Checked the actual Home activity and recovered about 300 MB of storage. |

## 01. VLAN routing and isolation
**Cisco Packet Tracer · UMGC networking lab**

My goal was to let three workstations communicate across VLANs while keeping a fourth isolated. A ping from A to B failed before routing was configured. They were on different /24 subnets and lacked working gateways. I configured a trunk between a Cisco 2960 switch and a Cisco 2811 router, then set up router subinterfaces for VLANs 10, 20 and 30. I left VLAN 99 outside the routed group.

### Logical topology

```mermaid
flowchart TB
    R["Cisco 2811 · Subinterfaces for VLANs 10, 20, 30"] ---|trunk| S["Cisco 2960"]
    S --- ABC["A, B, C · Routed VLANs 10, 20, 30"]
    S --- D["D · VLAN 99 · No router subinterface"]
```

### Connectivity tests

| Path | Expected | Observed |
| --- | --- | --- |
| A to B before routing | No path | 0 of 4 replies |
| A to B after routing | Reachable | 4 of 4 replies |
| A to C after routing | Reachable | 4 of 4 replies |
| A to D on VLAN 99 | Isolated | Unreachable |

I reopened the saved lab and passed **140 of 140 assessment checks**. The fourth result mattered as much as the second: connecting every workstation would have violated the design. A failed ping alone does not prove isolation, so I also checked the VLAN and routing configuration.

**[Python checker](check_lab.py) · [Lab data](results.csv)**

### Reproduce the results offline

```bash
python check_lab.py
```

Run `python check_lab.py` with Python 3 from the repository folder. It compares the four saved observations with the expected results. It sends no traffic. To simulate a configuration mistake, save a copy of `results.csv` as `copy.csv`, change the last observation to `reachable` and run `python check_lab.py copy.csv`. The check flags the unexpected path and returns exit code 1.

## 02. Trunking across two switches
**Cisco Packet Tracer · Separate campus LAN simulation**

I assigned student, faculty and management traffic to VLANs 10, 20 and 99. The switches shared a trunk. In this exercise I wanted students on different switches to communicate without adding a route to faculty or management.

I verified student-to-student connectivity across switches and checked that the other networks stayed separate. If a student could reach a local peer but not a peer across the trunk, I would check access-port membership and whether both switches carry VLAN 10 before changing gateway settings.

## 03. Windows network diagnostics
**Windows 11 · PowerShell · Personal troubleshooting**

A Windows PC showed three network interfaces. I used `Get-NetAdapter` and `netsh wlan show interfaces` to distinguish a disconnected wireless adapter, a VirtualBox host-only network and a physical Ethernet link negotiated at 2.5 Gbps.

| Destination | Replies | Observation |
| --- | --- | --- |
| Home gateway | 17 of 17 | Most replies under 1 ms |
| External IP | 5 of 5 | 5 ms per reply |

The results gave me a short wired baseline. The negotiated link speed describes the local connection, not the speed of my internet plan. It did not test Wi-Fi coverage, DNS or download speed. To investigate a wireless complaint, I would repeat the measurements on Wi-Fi from the affected room.

## 04. Fire TV launcher troubleshooting
**Fire OS · Android Debug Bridge · Personal project**

I installed and tested Aurora Home, an AI-assisted launcher for a Fire TV. The command to change the home activity returned success, but the original launcher still appeared first. I checked the activity that Fire OS actually selected for Home and found the original launcher. I kept it enabled and used a redirect, accepting a brief transition.

For a separate storage issue I measured free space with `df -h /data`, cleared a streaming app's cache rather than its saved data, and checked again. **Available storage rose from about 0.9 GB to 1.2 GB.** That showed a storage gain, not a measured speed improvement.

--
These are summaries of my coursework and personal tests. The Python checker and web presentation were prepared with AI assistance. No coursework files, private device identifiers or credentials are included.
