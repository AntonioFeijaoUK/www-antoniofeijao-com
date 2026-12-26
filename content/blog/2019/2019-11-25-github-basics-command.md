---
title: "Git and GitHub basic commands"
description: "GitHub and git basics cheat sheet with common commands and SSH key setup references for secure repository access."
date: 2019-11-25
lastmod: 2026-12-25
topics: [linux]
tags: ["coding", "linux", "training", "macos", "github"]
aliases:
  - "/blog/2019/11/25/github-basics-command/"
  - "/coding/linux/training/github-basics-command/"
---

GitHub and `git` basic commands

Some basic `git` commands, and working with SSH keys to update the repository

<https://docs.github.com/en/authentication/connecting-to-github-with-ssh/adding-a-new-ssh-key-to-your-github-account>

```bash

git clone


ssh-keygen -t ed25519 -C "my comment"

vim ~/.ssh/config

eval "$(ssh-agent -s)"

ssh-add "my-private-key..."


git remote set-url origin git@github.com:"USERNAME"/"REPOSITORY.git"


git status

git add .

git commit -m "message/comment about changes"

git push

git pull

```

* Another page with an intro - <https://dev.to/juni/git-and-github---must-know-commands-to-make-your-first-commit-333c>

## git with ssh key

1. First, create your SSH key with `ssh-keygen -t ed25519`, and protect it with a passphrase
2. Add the content of the `.pub` file to your GitHub account (Settings, SSH and GPG keys). Never share the private key
3. Check this setup - <https://medium.com/@czarpino/how-to-tell-git-which-ssh-key-to-use-c8574fb243fd>

## Good documentation about git commands

- <https://guide.freecodecamp.org/git>
- <https://guide.freecodecamp.org/git/git-push>
