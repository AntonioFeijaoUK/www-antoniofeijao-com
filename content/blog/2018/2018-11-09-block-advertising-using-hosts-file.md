---
title: "Block Advertising with a Hosts File on Linux"
description: "Linux bash walkthrough for building a hosts-based domain blocklist to reduce ads and malicious lookups by aggregating public sources and normalising entries."
date: 2018-11-09
lastmod: 2026-12-25
topics: [security]
tags: ["linux", "security", "dns", "bash", "shell-scripting", "block advertising"]
aliases:
  - "/blog/2018/11/09/block-advertising-using-hosts-file/"
  - "/linux/security/block-advertising-using-hosts-file/"
---

Blocking advertising and pop-ups using the hosts file

Full script file on GitHub [block-ads.sh](https://github.com/AntonioFeijaoUK/linux-scripts/blob/master/block-ads/block-ads.sh)

> [!NOTE]
> Remember, do not execute or run what you do not understand, use at your own risk!
>
> The full script needs root and replaces `/etc/hosts`. Before the first run, make the copy it restores from: `sudo cp /etc/hosts /etc/hosts_ORIGINAL`.

> [!NOTE]
> Update, December 2026: the block lists change over time. ZeuS Tracker, for example, was discontinued in July 2019. Check each URL before using it, and remove the ones that no longer return a list.

```sh
#!/bin/bash

#
# Version 2018-11-09 11:24
# Author #AntonioFeijaoUK
#
# Purpose:	Script to automate the update on /etc/hosts with entries about malicious or advertising domains sites,
# 			so that my computer or DNS-Server resolves these domains to 0.0.0.0, therefore avoiding/blocking the connection.
#
# Result:	"Cleaner" web-pages, safer navigation, faster loading pages as the extra mess/ads will not download.
#
# Updates:
#   2019-02-06 - Updated clean up script  awk '{print $1}'
#


echo -e "\n\n ...initiating LIST var with list of URLs... \n\n"


LIST="https://raw.githubusercontent.com/StevenBlack/hosts/master/hosts
https://mirror1.malwaredomains.com/files/justdomains
http://sysctl.org/cameleon/hosts
https://zeustracker.abuse.ch/blocklist.php?download=domainblocklist
https://s3.amazonaws.com/lists.disconnect.me/simple_tracking.txt
https://s3.amazonaws.com/lists.disconnect.me/simple_ad.txt
https://hosts-file.net/ad_servers.txt"


#echo ${LIST}

echo -e "\n\n ...going through the list and curl the domains to block... \n\n"

COUNT=1

for URL in $(echo ${LIST}) ; do
  echo -e "\n\n ...curl URL -->  ${URL} ... \n\n"
  curl ${URL} --output "list_${COUNT}.txt"
  COUNT=$(( ${COUNT} + 1 ))
done


echo -e "\n\n ...aggregating and clearing up the lists, removing duplicates... \n\n"

cat -v list_* | grep -v ^# | grep -v ^$ | sed -e 's/\^M//g' | sed s/'127.0.0.1'//g | sed s/'0.0.0.0'//g |  awk '{print $1}' | sed 's/[[:blank:]]//g' | grep '\.[a-zA-Z]' | grep -v 'localdomain$' | sort | uniq | sort > domains-list-to-block.txt



echo -e "\n\n ...adding 0.0.0.0 to the domains lists to protect from connection to the real IP... \n\n"

for DOMAIN in $(cat domains-list-to-block.txt); do
	echo "0.0.0.0   ${DOMAIN}" ;
done > new_hosts.txt

# (...) the rest, which updates /etc/hosts and flushes the DNS cache, is in the full script on GitHub
```
