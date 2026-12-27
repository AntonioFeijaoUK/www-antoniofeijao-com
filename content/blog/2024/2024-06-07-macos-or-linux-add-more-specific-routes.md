---
title: "macOS and Linux CLI, add a more specific network route"
description: "Networking command examples for adding more specific routes on macOS or Linux for targeted traffic path control."
date: 2024-06-07
lastmod: 2026-12-25
topics: [linux]
tags: ["macos", "linux", "networking", "routing"]
aliases:
  - "/blog/2024/06/07/macos-or-linux-add-more-specific-routes/"
  - "/macos/linux/networking/macos-cli-linux-add-a-more-specific-network-route/"
---

macOS and Linux CLI, add a more specific network route.

Below is just an example.
<!--more-->
Replace with your destination IP, gateway and specific interface.

On macOS (interfaces are usually named `en0`, `en1`, ...):

```bash
route get 1.1.1.1

# through a gateway
sudo route add -host 1.1.1.1 192.168.1.1

# or straight out of an interface, for example a VPN tunnel
sudo route add -host 1.1.1.1 -interface utun3
```

On Linux:

```bash
ip route get 1.1.1.1

# through a gateway
sudo ip route add 1.1.1.1/32 via 192.168.1.1 dev eth0

# or straight out of an interface, for example a VPN tunnel
sudo ip route add 1.1.1.1/32 dev tun0
```

Use the interface-only form when the destination is directly reachable on that interface. On Ethernet or Wi-Fi, an internet address needs the gateway.

These routes do not survive a reboot.

---

## Happy learning

by [Antonio Feijao UK](https://www.antoniofeijao.com/)
