# RouterOS 7.25.3 | JKT-R01 | sanitized lab reference
# Fresh four-port CHR only. Rename from highest port down to avoid name collisions.
# System ID, timestamp and inactive DHCP client omitted.
/ip settings set ipv4-high-fragment-thresh=4096.0KiB
/ipv6 settings set max-neighbor-entries=8192 min-neighbor-entries=2048 soft-max-neighbor-entries=4096
/interface ethernet set [ find default-name=ether4 ] comment=RESERVED-LAN disable-running-check=no name=ether5
/interface ethernet set [ find default-name=ether3 ] comment=BACKUP-WAN-TO-TRANSIT-R01 disable-running-check=no name=ether4
/interface ethernet set [ find default-name=ether2 ] comment=PRIMARY-WAN-TO-BDG-R01 disable-running-check=no name=ether3
/interface ethernet set [ find default-name=ether1 ] comment=MANAGEMENT disable-running-check=no name=ether2
/ip address add address=192.168.100.11/24 interface=ether2 network=192.168.100.0
/ip address add address=10.254.0.1/30 interface=ether3 network=10.254.0.0
/ip address add address=10.254.0.5/30 interface=ether4 network=10.254.0.4
/ip address add address=10.255.0.1/32 comment=ROUTER-ID interface=lo network=10.255.0.1
/routing ospf instance add name=OSPF-AIONA router-id=10.255.0.1 version=2 vrf=main
/routing ospf area add area-id=0.0.0.0 instance=OSPF-AIONA name=BACKBONE type=default
/routing ospf interface-template add area=BACKBONE cost=10 interfaces=ether3 type=ptp
/routing ospf interface-template add area=BACKBONE cost=20 interfaces=ether4 type=ptp
/routing ospf interface-template add area=BACKBONE interfaces=lo passive
/system identity set name=JKT-R01
