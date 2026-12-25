---
title: "Linux tee command: how it works, with examples"
description: "Linux tee command explained with practical examples for writing command output to files while keeping output visible in terminal."
date: 2020-04-04
lastmod: 2026-12-25
topics: [linux]
tags: ["linux", "bash", "shell-scripting", "parallel"]
aliases:
  - "/blog/2020/04/04/linux-command-tee-examples-how-it-works/"
  - "/linux/bash/linux-command-tee-examples-how-it-works/"
---

The `tee` command on the Linux command line, how `tee` works, simple explanations.

The `tee` command has one input and one or more exits or outputs.

Output to one or more files, or another command AND output to the screen.


`cat SAMPLE_FILE | tee this_file.log`

Use `tee -a` to append to the file instead of overwriting it.

```bash

INPUT >>> ----|-----  >>> output_file1 output_file2 output_file3 OR/AND | output_to_another_command
              |
              |
              |
              |
              |
              
              also >>>> output_to_screen (unless you `>/dev/null`)

```

---

Happy learning

[Antonio Feijao UK](https://www.antoniofeijao.com/)
