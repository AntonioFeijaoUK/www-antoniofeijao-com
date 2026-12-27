---
title: "Increase swap memory on a Raspberry Pi"
description: "Step-by-step guide to increasing Raspberry Pi swap memory via dphys-swapfile, restarting the service, and validating changes with system tools."
date: 2019-06-25
lastmod: 2026-12-25
topics: [raspberry-pi]
tags: ["linux", "raspberry-pi"]
aliases:
  - "/blog/2019/06/25/raspberry-pi-swap-memory/"
  - "/linux/raspberry-pi/raspberry-pi-swap-memory/"
---

Increase the swap memory size on a Raspberry Pi

> [!NOTE]
> Update, December 2026: this applies to versions of Raspberry Pi OS that use `dphys-swapfile`. Newer versions (Trixie, 2025) use [rpi-swap](https://github.com/raspberrypi/rpi-swap) instead, configured in `/etc/rpi/swap.conf`.

- First edit the swap configuration file

Change `CONF_SWAPSIZE` to your preference. The default is `100` (100MB)

For example, change it to `2048` (2GB)

`sudo vim /etc/dphys-swapfile`

- Second, restart the service

`sudo /etc/init.d/dphys-swapfile restart`

- Confirm

The default swap file location is `/var/swap`, check it with `ls -lh /var/swap`

`-rw------- 1 root root 2.0G Feb 29 20:20 /var/swap`

- `htop` - you can also confirm with `htop` to see memory, CPU and swap usage.

If you do not have `htop` installed, you can install it with `sudo apt-get install htop`

- source <https://gist.github.com/christroutner/bd76785627925746b7105f13d5f735fc>
