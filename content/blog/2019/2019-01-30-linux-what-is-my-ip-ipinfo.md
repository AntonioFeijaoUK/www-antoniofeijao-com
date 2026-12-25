---
title: "Find your public IP address from the Linux command line"
description: "Simple Linux command reference using ipinfo.io and curl to verify public IP details over HTTP and HTTPS for quick connectivity checks."
date: 2019-01-30
topics: [linux]
tags: ["linux", "webpage", "networking", "bash", "internet"]
aliases:
  - "/blog/2019/01/30/linux-what-is-my-ip-ipinfo/"
  - "/linux/webpage/networking/linux-what-is-my-ip-ipinfo/"
---

* <https://ipinfo.io/json>

`curl ipinfo.io/json`

or

`curl http://ipinfo.io/json` <-- a non-https connection (also what curl uses when you leave out the `http://`)

or

`curl https://ipinfo.io/json` <-- the https route can go through a different proxy or public IP.
