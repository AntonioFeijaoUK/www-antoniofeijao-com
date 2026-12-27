---
title: "Start a simple HTTP server with Python 3"
description: "Quick Python 3 tip for starting a simple local HTTP server from the current directory using the built-in http.server module."
date: 2019-11-20
lastmod: 2026-12-25
topics: [python]
tags: ["linux", "python-3", "aws", "dns"]
aliases:
  - "/blog/2019/11/20/python-3-http-server/"
  - "/linux/python-3/python-3-http-server/"
---

A quick and simple way to start a web server in the current directory with `Python 3`, using the module `http.server`


---

```bash
python3 -m http.server 8000 --directory . --bind 127.0.0.1
```

Then open <http://localhost:8000>.

Without `--bind 127.0.0.1`, the server listens on all network interfaces, so anyone on your network can read the files in that directory. It has no authentication or encryption, so do not use it in production.

---


Happy learning and keep practising!

[Antonio Feijao UK](https://antoniofeijao.com)
