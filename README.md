# AIONA P02 | Multi-vendor OSPF and WAN resiliency

**Aldrin Rivaldo Kumakauw** · GNS3 · MikroTik CHR · FRRouting · Docker · Python

How long does connectivity take to recover when a WAN link stops forwarding but still appears up? Across ten trials, the Jakarta router reached the Bandung loopback through the transit router after every primary path failure. Mean estimated interruption was **34.40 s with silent packet loss** and **1.16 s with Suspend Link**.

![Estimated interruption across ten trials](analysis/failover.png)

[Results and test procedure](analysis/README.md) · [Trial data](analysis/trials.csv) · [Python analysis](analysis/analyze.py)

## Lab topology

```mermaid
flowchart TD
    J["JKT-R01 · 10.255.0.1"] ---|"10.254.0.0/30 · cost 10"| B["BDG-R01 · 10.255.0.2"]
    J ---|"10.254.0.4/30 · cost 20"| T["TRANSIT-R01 · 10.255.0.3"]
    T ---|"10.254.0.8/30 · cost 20"| B
```

| Router configuration | Management | First WAN interface | Second WAN interface |
|---|---|---|---|
| [JKT-R01](configs/JKT-R01.rsc) | ether2 · 192.168.100.11/24 | ether3 · 10.254.0.1/30 | ether4 · 10.254.0.5/30 |
| [BDG-R01](configs/BDG-R01.conf) | eth0 · 192.168.100.12/24 | eth1 · 10.254.0.2/30 | eth2 · 10.254.0.9/30 |
| [TRANSIT-R01](configs/TRANSIT-R01.conf) | eth0 · 192.168.100.13/24 | eth1 · 10.254.0.6/30 | eth2 · 10.254.0.10/30 |

All WAN interfaces use point-to-point OSPFv2 in area 0. Each router advertises its passive /32 loopback and uses that address as its router ID. Management interfaces stay outside OSPF.

## Forwarding checks

During failover, traceroute from 10.255.0.1 reached 10.255.0.2 through 10.254.0.6. After clearing the last fault, both Jakarta neighbors reached Full. The route to 10.255.0.2/32 again used 10.254.0.2 on ether3. A new traceroute reached Bandung in one hop with six replies out of six.

### Why a WAN address could still fail

In a separate silent-failure check, TRANSIT-R01 had two equal-cost next hops for 10.254.0.0/30 at metric 30. Changing the source changed the selected path to the same Bandung WAN address.

| Source on TRANSIT-R01 | Destination | Linux route lookup | Ping replies |
|---|---|---|---|
| 10.254.0.6 | 10.254.0.2 | 10.254.0.9 via eth2 (Bandung) | 5/5 |
| 10.254.0.10 | 10.254.0.2 | 10.254.0.5 via eth1 (Jakarta) | 0/5 |
| 10.255.0.3 | 10.254.0.2 | 10.254.0.5 via eth1 (Jakarta) | 0/5 |

Jakarta still considered the failed /30 directly connected. Its ARP entry for 10.254.0.2 showed failed. Traffic sent to Jakarta for that address therefore encountered the impaired segment. The Bandung loopback had its own route through transit. Testing both addresses separated site reachability from primary-link reachability.

## Configuration scope

The three text files are transcriptions of console screenshots. Review them in an isolated lab before use. Import and restart testing of these copies remains unverified.

- RouterOS 7.25.3 uses four original Ethernet ports, renamed ether1–ether4 to ether2–ether5. The script renames the highest port first to avoid collisions on a fresh four-port CHR. It assumes an existing lo interface, no conflicting configuration and no existing ether5. The loopback prefix is explicit. The timestamp, system ID and inactive DHCP client referencing *2 were omitted. Do not reapply the script to the running router.
- FRRouting 10.6.2_git files contain the displayed running configurations. Each container needs its own persistent /etc/frr directory, zebra and ospfd enabled, and IPv4 forwarding enabled for transit. The archive excludes container images, daemon files and VM state.

## Test Evidence

[View all failover trials and failback verification](evidence/failover/README.md)
