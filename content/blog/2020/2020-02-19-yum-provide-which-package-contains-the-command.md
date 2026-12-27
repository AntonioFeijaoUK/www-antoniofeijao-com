---
title: "Find which yum package provides a command"
description: "How to identify which yum package provides a missing Linux command, demonstrated with troubleshooting steps on Amazon Linux."
date: 2020-02-19
lastmod: 2020-02-20
topics: [linux]
tags: ["linux", "networking", "bash", "shell-scripting", "wireshark"]
aliases:
  - "/blog/2020/02/19/yum-provide-which-package-contains-the-command/"
  - "/linux/networking/yum-provide-which-package-contains-the-command/"
---

See how to find the package you will need to install for the command you are looking for. For example, I was looking for the `tshark` command, but a simple `yum search tshark` was not returning any results. See how I found the Linux command.

I ran this on an EC2 instance with `Amazon Linux 2`; I wanted to run the command `tshark` but this was not available.

So, I searched for it with `yum search tshark` and the package was not found.

I did some quick research online and found [here](https://www.question-defense.com/2010/03/07/install-tshark-on-centos-linux-using-the-yum-package-manager) a command that almost got forgotten!

`yum whatprovides {COMMAND}`

I decided to write this article to remind me of this command and it might be useful for you too.

In this case, the `tshark` command is in the `wireshark` package.

![yum whatprovides tshark](/assets/images/tshark-install-yum-whatprovides.webp)

Try with other commands. Was this useful to you?


---

Happy learning

[Antonio Feijao UK](https://www.antoniofeijao.com/)
