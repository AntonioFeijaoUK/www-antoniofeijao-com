---
title: "Run commands in parallel with xargs"
description: "Quick introduction to xargs parallel execution in Linux for speeding repeated commands over lists of inputs."
date: 2020-04-04
lastmod: 2026-12-25
topics: [linux]
tags: ["linux", "bash", "shell-scripting", "parallel"]
aliases:
  - "/blog/2020/04/04/linux-command-xargs-for-parallel-execution/"
  - "/linux/bash/linux-command-xargs-for-parallel-execution/"
---

The `xargs` command can be used to "speed up" Linux commands by running the same command multiple times in parallel.

> WORK IN PROGRESS

`cat FILE_WITH_ARGUMENTS | xargs -n1 -P10 COMMAND`

`-n1` passes one argument to each command (arguments are split on spaces as well as new lines; use `-L1` for one line at a time)

`-P10` runs up to 10 parallel commands at the same time


---

Happy learning

[Antonio Feijao UK](https://www.antoniofeijao.com/)
