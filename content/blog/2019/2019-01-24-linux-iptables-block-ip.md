---
title: "Block an IP address or port with iptables"
description: "Linux iptables cheat sheet covering IP and port blocking, rule removal, and saving firewall changes for persistent host-level traffic control."
date: 2019-01-24
lastmod: 2026-12-25
topics: [linux]
tags: ["linux", "training", "security", "networking"]
aliases:
  - "/blog/2019/01/24/linux-iptables-block-ip/"
  - "/linux/training/linux-iptables-block-ip/"
---

Linux iptables, quick, simple and effective way to block an IP address or subnet range.

Rules are checked from top to bottom and the first match wins. `-A` adds the rule to the end of the list, so an earlier rule that accepts the traffic still lets it in. In that case, use `-I INPUT` instead of `-A INPUT` to put the block at the top. The `INPUT` chain only covers traffic to the host itself; use `FORWARD` for traffic it routes.

## Syntax for Linux iptables command to block or drop an IP address

`iptables -A INPUT -s IP-ADDRESS -j DROP`

## Example for Linux iptables command to block an IP

`# iptables -A INPUT -s 65.55.44.100 -j DROP`

## Example for Linux iptables command to block a port for a specific IP address

`# iptables -A INPUT -s 65.55.44.100 -p tcp --destination-port 25 -j DROP`

## Example to remove or unblock an IP address from the iptables list

`# iptables -D INPUT -s xx.xxx.xx.xx -j DROP`

`# iptables -D INPUT -s 65.55.44.100 -j DROP`

## Remember to save your iptables!

`# service iptables save` on Red Hat and CentOS (package `iptables-services`)

`# netfilter-persistent save` on Debian and Ubuntu (package `iptables-persistent`)

[source](https://www.cyberciti.biz/faq/how-do-i-block-an-ip-on-my-linux-server/)
