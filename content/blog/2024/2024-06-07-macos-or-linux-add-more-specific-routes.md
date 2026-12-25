---
title: "MacOS CLI Linux, add a more specific network route"
description: "Networking command examples for adding more specific routes on macOS or Linux for targeted traffic path control."
date: 2024-06-07
topics: [linux]
tags: ["macos", "linux", "networking", "routing"]
aliases:
  - "/blog/2024/06/07/macos-or-linux-add-more-specific-routes/"
  - "/macos/linux/networking/macos-cli-linux-add-a-more-specific-network-route/"
---

MacOS CLI Linux, add a more specific network route.

Bellow is just an example.
<!--more-->
Replace with your IP and specific interface.

```bash
route get 1.1.1.1

sudo route add -host 1.1.1.1 -interface eth0
```

---

## Happy learning

by [Antonio Feijao UK](https://www.antoniofeijao.com/)
