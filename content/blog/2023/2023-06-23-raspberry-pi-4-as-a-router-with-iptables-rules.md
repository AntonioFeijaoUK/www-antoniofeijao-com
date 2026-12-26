---
title: "Raspberry Pi 4 Router Setup with iptables"
description: "Detailed Raspberry Pi 4 routing guide using native iptables rules to learn packet flow, NAT, and stateful filtering."
date: 2023-06-23
lastmod: 2026-12-25
topics: [raspberry-pi]
tags: ["raspberrypi", "networking", "linux", "ufw", "routing", "security"]
aliases:
  - "/blog/2023/06/23/raspberry-pi-4-as-a-router-with-iptables-rules/"
  - "/raspberrypi/networking/linux/using-a-raspberry-pi-4-as-a-router-with-iptables/"
---

Using a Raspberry Pi 4 as a router with `iptables`. With `iptables` we need to know more about what we are doing. `ufw` is great, it works as a layer on top of `iptables` for easy management. However, you will not learn the real "thing", the network flow details, the beauty of "source" and "destination", and more...

So, I want to learn more, therefore I went on to learn the details of `iptables`, source and destination IPs, NAT (MASQUERADE), source and destination ports, states...

> [!NOTE]
> Update, December 2026: this post was written for Raspberry Pi OS Bullseye or earlier. Since Bookworm (October 2023), the boot files are in `/boot/firmware/` (for example `/boot/firmware/cmdline.txt`), and NetworkManager replaces `dhcpcd`, so set static IPs and metrics with `nmcli` or `nmtui` instead of `/etc/dhcpcd.conf`.

## the raspberry pi 4 basics

### raspberry pi 4 updates

```bash
apt update && apt upgrade -y

apt autoremove -y

## to save and restore the rules in /etc/iptables/ at boot

apt install iptables-persistent

## useful

apt install dnsutils
```

### raspberry pi 4 disable `ipv6` at boot

`vim /boot/cmdline.txt` and add `ipv6.disable=1` to the end of the line (the file must stay as one single line)

example

```bash
console=tty1 root=PARTUUID=xxxxXXxx-xx rootfstype=ext4 fsck.repair=yes rootwait ipv6.disable=1
```


### raspberry pi 4 enable `IPv4` forwarding and disable `IPv6`

* cat `/etc/sysctl.d/local.conf`

```bash
net.ipv4.ip_forward=1

net.ipv6.conf.all.disable_ipv6 = 1
net.ipv6.conf.default.disable_ipv6 = 1
net.ipv6.conf.lo.disable_ipv6 = 1
```

---

## raspberry pi 4 nat with `iptables`

* cat `reset-iptables.sh`

```bash
#!/bin/bash -x
##
## source - https://www.linode.com/docs/guides/linux-router-and-ip-forwarding/
##
## 2023-06 - adapted and tweaked by AntonioFeijaoUK
##

## reset iptables
## set the default policies first, so that flushing the rules cannot lock you out of SSH
iptables -P INPUT ACCEPT
iptables -P OUTPUT ACCEPT
iptables -P FORWARD ACCEPT
iptables -F
iptables -X
iptables -t nat -F
iptables -t nat -X
iptables -t mangle -F
iptables -t mangle -X

## enable forwarding packets
iptables -A FORWARD -j ACCEPT

## detecting the default route interface
GATEWAY_INTERFACE=$(route -n | grep ^'0.0.0.0' | rev | cut -f 1 -d ' ' | rev | head -n1)
echo "your gateway interface is : ${GATEWAY_INTERFACE}"

## enable NAT on the outside interface for the internal subnet SOURCE_SUBNET
SOURCE_SUBNET="192.168.0.0/24"
iptables -t nat -s ${SOURCE_SUBNET} -I POSTROUTING -o ${GATEWAY_INTERFACE} -j MASQUERADE

## other good sources with detailed info
# - https://raspberrytips.com/raspberry-pi-firewall/
# - https://www.packetswitch.co.uk/raspberry/
## - enable established connections - this is not needed as the FORWARD is set to default ACCEPT
#iptables -A FORWARD -i eth0 -o wlan0 -m state --state RELATED,ESTABLISHED -j ACCEPT
#iptables -A FORWARD -i eth0 -d ${SOURCE_SUBNET} -m state --state RELATED,ESTABLISHED -j ACCEPT
#iptables -A FORWARD -i wlan0 -o eth0 -j ACCEPT

## save IPv4 iptables
iptables-save | sudo tee /etc/iptables/rules.v4


##################################################################
### similar but for IPv6 and to block by default
ip6tables -F
ip6tables -X
ip6tables -t nat -F
ip6tables -t nat -X
#ip6tables -t mangle -F
#ip6tables -t mangle -X
ip6tables -P INPUT DROP
ip6tables -P OUTPUT DROP
ip6tables -P FORWARD DROP

## enable forwarding packets
ip6tables -A FORWARD -j DROP

## enable NAT on the outside interface
#iptables -t nat -s 192.168.0.0/24 -I POSTROUTING -o enp0s3 -j MASQUERADE

## save IPv6 iptables
ip6tables-save | sudo tee /etc/iptables/rules.v6


## USEFUL COMMANDS

echo "

useful command to check that your NAT MASQUERADE is working

	\`iptables -t nat -L -nv\`

"

```

> [!IMPORTANT]
> This script routes and NATs, it does not filter: `INPUT` and `FORWARD` accept everything. If the outside interface is on a network you do not trust, add rules to allow only established connections and what you need, then set those policies to `DROP`.

---

## raspberry pi 4 static IP, dhcp and gateway metrics

* `cat /etc/dhcpcd.conf | egrep -v '^#|^$'`

```bash
hostname
clientid
persistent
option rapid_commit
option domain_name_servers, domain_name, domain_search, host_name
option classless_static_routes
option interface_mtu
require dhcp_server_identifier
slaac private
interface wlan0
metric 300
static domain_name_servers=94.140.14.15 94.140.15.16
interface eth0
domain antoniofeijaouk.local
search antoniofeijaouk.local
metric 200
static ip_address=192.168.0.4/24
static routers=192.168.0.1
static domain_name_servers=94.140.14.15 94.140.15.16
```

## raspberry pi 4 - verify the upstream dns servers

```bash
resolvconf -l

resolvectl status
```

---

Happy learning,

[Antonio Feijao UK](https://www.antoniofeijao.com)
