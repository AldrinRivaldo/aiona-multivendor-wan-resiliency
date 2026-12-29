# AIONA | Multi-vendor OSPF failover

Traffic reached the Bandung loopback through TRANSIT-R01 in all ten GNS3 trials. The mean estimated interruption was 1.16 seconds when the primary link was suspended and 34.40 seconds when it silently dropped all packets.

![Estimated service interruption in seconds across five trials per scenario](failover.png)

| Primary link condition | Mean | Median | Range | Failed probes | Loss |
|---|---:|---:|---:|---:|---:|
| Suspend Link | 1.16 s | 1.40 s | 0.60–1.40 s | 29 / 1,750 | 1.66% |
| Silent failure | 34.40 s | 35.20 s | 31.20–37.60 s | 860 / 1,750 | 49.14% |

## Test design

JKT-R01 (MikroTik RouterOS) and BDG-R01 (FRRouting) used a direct OSPF area 0 link with cost 10. The alternate path crossed TRANSIT-R01 (FRRouting) over two links with cost 20 each.

1. Verify both neighbors are Full and the active route to 10.255.0.2/32 uses 10.254.0.2 on ether3.
2. On JKT-R01 run `/ping 10.255.0.2 src-address=10.255.0.1 interval=200ms count=350`.
3. During the ping, suspend the direct GNS3 link or apply 100% packet loss while leaving the link up. Keep the fault active through traceroute.
4. Run `/tool traceroute 10.255.0.2 src-address=10.255.0.1`. The observed hops were 10.254.0.6 and 10.255.0.2. Reply TTL changed from 64 to 63.
5. Resume the link or clear the filter. Verify the primary route before repeating.

## Measurement

The [trial data](trials.csv) records sequence boundaries and full-run counters transcribed from RouterOS. RTT statistics cover successful replies across both paths. Each interruption estimate equals the first recovered sequence minus the first failed sequence, multiplied by 0.2 seconds. The script checks that this gap equals sent minus received in every trial.

For example, silent trial 5 lost probes 52–234. Sequence 229 returned a local host-unreachable error. Sequence 235 was the first echo reply after the gap. The estimate is 183 × 0.2 = 36.6 seconds.

The longer gaps are consistent with waiting for neighbor expiry under 10-second Hello and 40-second Dead intervals. The timing of the last received Hello can vary across trials. Ping measures end-to-end disruption and cannot isolate OSPF detection, SPF calculation or route installation time. Loss percentages apply to these 350-probe windows only.

## Reproduce

Run `python3 analyze.py` in this directory with Python 3 and Matplotlib 3.4 or later. The script prints summary statistics and regenerates the figure.
