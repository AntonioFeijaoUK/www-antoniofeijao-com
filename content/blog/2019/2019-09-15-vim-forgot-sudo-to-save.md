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

Opened a file in vim and forgot to sudo, and now?

I forgot to use `sudo vim` to open the file and now cannot save it within vim.

Here is the solution:

`:w !sudo tee %`

This sends the contents of the buffer to `sudo tee`, which writes to the current file (`%`). Vim then warns that the file has changed outside the editor; press `L` to load it.

- source <https://intelligentbee.com/2017/06/08/save-file-vim-forgetting-use-sudo/>
