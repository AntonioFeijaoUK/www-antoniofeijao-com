---
title: "Python 3: create and activate a Python virtual environment"
description: "Beginner guide for creating and activating Python 3 virtual environments to isolate dependencies and improve project hygiene."
date: 2021-12-17
lastmod: 2021-12-17
topics: [python]
tags: ["coding", "python3", "aws", "javascript", "themes", "css", "html"]
aliases:
  - "/blog/2021/12/17/python3-create-and-active-a-python-virtual-environment/"
  - "/coding/python3/python3-create-and-active-a-python-virtual-environment/"
---

## Intro to Python3 environments

While using Python, you might want to use a separate environment to keep `pip` packages separate from other environments  
or separate from your main operating system.

Python virtual environments are one of the options for that.  
Of course, you could use containers, but here I just want a quick and simple virtual environment to run Python code.


Official page and documentation: <https://docs.python.org/3/library/venv.html>

## Python 3 creating a virtual environment

`python3 -m venv /path/to/new/virtual/environment`

- `-m` runs a Python module as a script
- `venv` is the virtual environment module
- `/path/to/new/virtual/environment` is the folder/directory for the virtual environment

---

## Python 3 activating a virtual environment

`source <venv>/bin/activate`

Replace `<venv>` with the path you used above. This is for `bash` or `zsh` on Linux and macOS. Run `deactivate` when you want to leave the environment.

---

Happy learning!

[Antonio Feijao UK](https://www.antoniofeijao.com/)
