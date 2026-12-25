---
title: "Python3 create and active a python virtual environment"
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
or separate from your main operation system.

Python virtual environments is on of the options for that.  
Of course you could use containers but here I just want a quick and simple virtual environment to run python code.


Official page and documentation <https://docs.python.org/3/library/venv.html>

## Python 3 creating a virtual environment

`python3 -m venv /path/to/new/virtual/environment`

`-m` use for python module
`venv` virtual environment module
`/path/to/new/virtual/environment` folder/directory for the virtual environment

---

## Python 3 activating a virtual environment

`source <venv>/bin/activate`

---

Happy learning!

[Antonio Feijao UK](https://www.antoniofeijao.com/)
