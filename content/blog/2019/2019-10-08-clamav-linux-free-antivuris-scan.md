---
title: "Scan Linux for malware with ClamAV"
description: "Linux ClamAV quick guide for free antivirus scanning, basic installation commands, and practical host-level malware check usage."
date: 2019-10-08
lastmod: 2026-12-25
topics: [security]
tags: ["linux", "security", "bash"]
aliases:
  - "/blog/2019/10/08/clamav-linux-free-antivuris-scan/"
  - "/linux/security/clamav-linux-free-antivuris-scan/"
---

Linux Clam AntiVirus ClamAV

![ClamAV](https://www.clamav.net/assets/clamav-trademark.png)

- ClamAV's logo

- Runs on Amazon Linux, Red Hat Linux, Ubuntu, macOS, Raspberry Pi, ...

## ClamAV is an open source antivirus engine for detecting trojans, viruses, malware & other malicious threats.

- Official page - [https://www.clamav.net/](https://www.clamav.net/)

---

## Basic installation ClamAV Linux open source antivirus

macOS - `brew install clamav`

Raspberry Pi OS, Ubuntu - `sudo apt-get install clamav`

Amazon Linux, Red Hat, CentOS, Fedora - `sudo yum install clamav clamav-update` (Red Hat, CentOS and Amazon Linux 2 need the EPEL repository enabled first)

---

## Using ClamAV freshclam and clamscan

```bash

## updates the anti-virus signature database
## (if freshclam already runs as a service, it updates by itself and this can fail because the log file is locked)

sudo freshclam -v


## executes the scan-antivirus, -->> ATTENTION to the `--remove` flag, this deletes files, including false positives!
##
## consider running the command first without the `--remove` flag.

sudo clamscan --infected --remove --recursive=yes .

```

## brief explanation

- `sudo`       - run the command as superuser or root
- `clamscan`   - runs the ClamAV scanner
- `-v`         - run in verbose mode
- `--infected` - only output infected files (unless you also specify verbose)
- `--remove`   - removes (deletes) files detected as infected

## official manual: man freshclam, man clamscan

Use `man freshclam` or `man clamscan` for the official command line manual.
