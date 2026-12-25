---
date: 2024-06-07
title: "MacOS CLI Linux, add a more specific network route"
description: "Networking command examples for adding more specific routes on macOS or Linux for targeted traffic path control."
excerpt_separator: <!--more-->
categories:
  - macos
  - linux
  - networking
  - routing
tags:
  - macos
  - linux
  - networking
  - routing
topic: linux
redirect_from:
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
