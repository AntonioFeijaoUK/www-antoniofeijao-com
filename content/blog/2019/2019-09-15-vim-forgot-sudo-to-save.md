---
title: "Save a file in Vim when you forgot sudo"
description: "Vim tip for recovering and saving a file when you forgot to open it with sudo, including practical command-line workaround steps."
date: 2019-09-15
topics: [linux]
tags: ["linux", "security", "sudo", "root"]
aliases:
  - "/blog/2019/09/15/vim-forgot-sudo-to-save/"
  - "/linux/vim-forgot-sudo-to-save/"
---

vim and forgot to sudo and now?

`vim` forgot to `sudo`

Forgot to `sudo vim` before opening the file and now cannot save the file within vim.

Here is the solution:

`:w !sudo tee %`

- source <https://intelligentbee.com/2017/06/08/save-file-vim-forgetting-use-sudo/>
