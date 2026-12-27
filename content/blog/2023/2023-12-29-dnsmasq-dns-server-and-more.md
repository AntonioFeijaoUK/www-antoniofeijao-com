---
title: "Linux dnsmasq options, dns-server and more"
description: "Practical dnsmasq notes and options overview for lightweight DNS server setup and local network resolution management."
date: 2023-12-29
lastmod: 2026-12-25
topics: [linux]
tags: ["linux", "dns", "dnsmasq"]
aliases:
  - "/blog/2023/12/29/dnsmasq-dns-server-and-more/"
  - "/linux/dns/dnsmasq/linux-dnsmasq-options-dns-server-and-more/"
---

Linux dnsmasq options, dns-server and more.

More about dnsmasq here - <https://en.wikipedia.org/wiki/Dnsmasq>

---

Starting with an example of a DHCP pool definition for dnsmasq

```bash
(...)

 dhcp-range=192.168.100.101,192.168.100.199,255.255.255.0,8h   # dhcp range
 dhcp-option=3,192.168.100.20                                  # default-gateway
 dhcp-option=6,1.1.1.3,1.0.0.3                                 # dns
 dhcp-option=15,mylocalnetwork.local                           # local-domain
 dhcp-option=vendor:MSFT,1,2i                                  # tells Windows clients to disable NetBIOS over TCP/IP

(...)
```

Disabling NetBIOS over TCP/IP can improve security by reducing the attack surface of a system. However, it may also impact the functionality of certain legacy applications and networked devices that rely on NetBIOS.

> [!NOTE]
> Correction, December 2026: this example used `dhcp-option=44,0.0.0.0` to disable NetBIOS. That does not disable it. Option 44 sets the NetBIOS name (WINS) server, and dnsmasq replaces `0.0.0.0` with its own address. Microsoft's vendor option 1 with value 2 is the one that [disables NetBIOS over TCP/IP](https://learn.microsoft.com/en-us/troubleshoot/windows-server/networking/disable-netbios-tcp-ip-using-dhcp).

And with the command `dnsmasq --help dhcp` you get the output below, which shows what options are available and what they are.

```bash
Known DHCP options:
  1 netmask
  2 time-offset
  3 router
  6 dns-server
  7 log-server
  9 lpr-server
 13 boot-file-size
 15 domain-name
 16 swap-server
 17 root-path
 18 extension-path
 19 ip-forward-enable
 20 non-local-source-routing
 21 policy-filter
 22 max-datagram-reassembly
 23 default-ttl
 26 mtu
 27 all-subnets-local
 31 router-discovery
 32 router-solicitation
 33 static-route
 34 trailer-encapsulation
 35 arp-timeout
 36 ethernet-encap
 37 tcp-ttl
 38 tcp-keepalive
 40 nis-domain
 41 nis-server
 42 ntp-server
 44 netbios-ns
 45 netbios-dd
 46 netbios-nodetype
 47 netbios-scope
 48 x-windows-fs
 49 x-windows-dm
 58 T1
 59 T2
 60 vendor-class
 64 nis+-domain
 65 nis+-server
 66 tftp-server
 67 bootfile-name
 68 mobile-ip-home
 69 smtp-server
 70 pop3-server
 71 nntp-server
 74 irc-server
 77 user-class
 80 rapid-commit
 93 client-arch
 94 client-interface-id
 97 client-machine-id
119 domain-search
120 sip-server
121 classless-static-route
125 vendor-id-encap
150 tftp-server-address
255 server-ip-address
```

---

Happy learning,

[Antonio Feijao UK](https://www.antoniofeijao.com/)
