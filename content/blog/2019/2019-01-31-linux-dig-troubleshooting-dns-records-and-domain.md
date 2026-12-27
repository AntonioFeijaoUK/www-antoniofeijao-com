---
title: "Troubleshoot DNS records with dig"
description: "Basic dig command usage for DNS troubleshooting, showing how to query specific record types against chosen DNS servers from Linux."
date: 2019-01-31
topics: [linux]
tags: ["aws", "linux", "dns"]
aliases:
  - "/blog/2019/01/31/linux-dig-troubleshooting-dns-records-and-domain/"
  - "/aws/linux/linux-dig-troubleshooting-dns-records-and-domain/"
---

Sample usage of the Linux `dig` command for DNS troubleshooting

`dig DOMAIN RECORD-TYPE @DNS-SERVER`

For example, `dig example.com MX @1.1.1.1`
