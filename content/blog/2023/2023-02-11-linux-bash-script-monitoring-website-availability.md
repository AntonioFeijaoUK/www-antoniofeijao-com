---
title: "Linux bash script, basic script that records the website availability HTTP code 200s, 300s, 400s, 500s"
description: "Bash script example to monitor website availability and log HTTP response status classes for basic uptime tracking."
date: 2023-02-11
lastmod: 2026-12-27
topics: [linux]
tags: ["linux", "bash", "script", "monitor", "for-loop", "while-true"]
aliases:
  - "/blog/2023/02/11/linux-bash-script-monitoring-website-availability/"
  - "/linux/bash/script/linux-bash-script-basic-script-that-records-the-website-availability-http-code-200s-300s-400s-500s/"
---

Linux bash script, a basic script that records the website availability HTTP code 200s, 300s, 400s, 500s

!["Linux bash script, basic script that records the website availability HTTP code 200s, 300s, 400s, 500s"](/assets/images/linux-bash-script-monitor-website-availability.jpg)

To do next... colour coding alerts maybe?!

<!--more-->

## the-linux-bash-script

```bash
#!/bin/bash

IFS='
'

LIST_URLs="https://www.antoniofeijao.com/
https://www.antoniofeijao.pt/
https://www.antoniocloud.com/
https://antonio.cloud/
https://www.cyberantonio.com/
https://www.cloudsecurity.cc/
https://www.securitygames.net/
https://www.root.pt/
https://www.ninja.pt/
https://www.ntp.pt/"


for URL in $(echo ${LIST_URLs} | tr '\ ' '\n'); do
    while true; do
        LOGS="${URL:8:-1}-$(date +%F).txt" && \
        DATE=$(date +%F-%H%M-%Ss) && \
        RESULT=$(curl -I ${URL} --silent --max-time 10 | head -n 1) && \
        echo -e "${DATE}; \t ${URL}; \t ${RESULT}" >> ${LOGS} && \
        sleep 15
    done &
done

```

The loops keep running in the background, one for each URL. If the site does not answer within 10 seconds, the result is empty. To stop them, run `pkill -f` with the name of the script, for example `pkill -f monitor.sh`.

---

Happy learning,

[Antonio Feijao](https://www.antoniofeijao.com/)


#cyberantonioctf
