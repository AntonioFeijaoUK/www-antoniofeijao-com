---
title: "Linux find command examples"
description: "Linux find command notes with practical examples and warnings, including safer usage patterns for powerful options like -exec."
date: 2019-10-11
topics: [linux]
tags: ["linux", "security", "bash"]
aliases:
  - "/blog/2019/10/11/linux-find-command/"
  - "/linux/linux-find-command/"
---

Linux find command

> [!WARNING]
> Use the flag `-exec` with care.
> Try the `find` command without the `-exec rm {} \;` first, to see which files are found.

```bash

find . -type f -name 'desktop.ini' -exec rm {} \;

find . -type f -name '.DS_Store' -exec rm {} \;

```
