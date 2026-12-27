---
title: "Docker images and containers: basics and security"
description: "Docker basics and security-focused starter notes covering image/container commands and practical hardening considerations for safer container usage."
date: 2020-01-14
lastmod: 2026-12-25
topics: [security]
tags: ["training", "aws", "containers", "docker", "cloud", "security", "best-practices"]
aliases:
  - "/blog/2020/01/14/docker-images-and-containers-start-with-basic-and-bonus-advanced-security/"
  - "/training/aws/containers/docker-images-and-containers-start-with-basic-and-bonus-advanced-security/"
---

Docker images and containers: start with the basics, plus bonus advanced security.

## Sample basic commands for Docker containers and images

`docker --help` - list the help options for the `docker` command

`docker run --help` - list the help options for the `docker run` command

`docker images` - list your local Docker images

`docker ps` - list local running Docker containers

`docker ps -a` - list all local Docker containers, running and stopped

`docker rm f66ae9b25d96` - remove the stopped Docker container with ID f66ae9b25d96

`docker run --rm centos:7 tail -f /dev/null` - runs a Docker container from the image `centos:7`, keeps the container running with the `tail -f /dev/null` command, and removes the container when it stops (`--rm`). CentOS 7 reached end of life on 30 June 2024, so use a supported image for anything new

`docker exec -it 513ee56fde09 /bin/sh` - interactive shell in a container that is already running

`docker exec -it -u root 8891619cbcf0 /bin/sh` - interactive shell as the `root` user inside the container (NOT RECOMMENDED, security risk). Many images already run as `root` by default, so set a non-root `USER` in your own images

`docker kill 513ee56fde09` - kills the running Docker container immediately. Prefer `docker stop`, which gives the process time to shut down cleanly

`docker run ubuntu` - runs a Docker container from the `ubuntu` image. It will download the Docker image `ubuntu:latest` from [Docker Hub](https://hub.docker.com/) if it does not find it locally on the machine.

`docker pull amazonlinux` - downloads or updates the local Docker image named `amazonlinux:latest`

`docker commit 3808b8454239 centos-suresh:v01` - saves the current container as an image, from which you can run more containers later

(...)

---

## Bonus advanced security with Docker containers and images

- [Keynote: Running with Scissors - Liz Rice, Technology Evangelist, Aqua Security](https://youtu.be/ltrV-Qmh3oY)

- More to come

`chroot`

`unshare`

`....`

---

Happy learning

[Antonio Feijao UK](https://www.antoniofeijao.com/)
