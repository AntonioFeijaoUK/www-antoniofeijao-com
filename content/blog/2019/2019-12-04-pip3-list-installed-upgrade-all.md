---
title: "List and upgrade all pip3 packages"
description: "Python pip3 command examples to list installed packages and batch-upgrade them, with practical terminal workflow snippets."
date: 2019-12-04
lastmod: 2026-12-25
topics: [python]
tags: ["python-3", "linux", "pip3", "shell-scripting"]
aliases:
  - "/blog/2019/12/04/pip3-list-installed-upgrade-all/"
  - "/python-3/linux/pip3-list-installed-upgrade-all/"
---

So, I want to list the packages installed with `pip3` and now that I can see them, I want to update them all.

## List `pip3` installed packages

```shell
pip3 list
```

---

## Update all my pip3 packages

With a `for` loop, you can loop through all your packages, exclude what is not a package and run the command `pip3 install --upgrade {package}` on the installed packages.

```bash
for n in $(pip3 list | awk '{print $1}' | grep -Ev 'Package|^-'); do
    pip3 install --upgrade ${n} ;
done
```

---

## pip update outdated packages

> Just another way of doing it.

```bash
for package in $(pip list -o | cut -f 1 -d ' ' | tail -n +3); do pip install --upgrade ${package}; done
```

---

If you know a better way, do let me know! :)

Beware of package dependencies, and of minimum and maximum versions: upgrading packages one by one can break them. Run `pip3 check` afterwards to find conflicts.

Run this inside a virtual environment, not on your operating system's Python. Recent Linux distributions and Homebrew block it there with an `externally-managed-environment` error, for good reason.

Use at your own risk.


Happy learning,

Antonio Feijao
