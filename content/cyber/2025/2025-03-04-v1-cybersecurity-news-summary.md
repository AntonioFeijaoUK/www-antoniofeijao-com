---
title: "Cybersecurity news summary: 4 March 2025 (edition 1)"
description: "Cybersecurity news summary for 4 March 2025 v1 covering actively exploited VMware flaws, CACTUS and Black Basta overlap, and large-scale Eleven11Bot IoT DDoS activity."
date: 2025-03-04
lastmod: 2026-12-27
tags: ["cybernews", "ai-generated", "cybernewssummary2025", "cybernewssummary2025-03-04", "summary", "cyberattack", "ransomware", "iotsecurity", "remotecodeexecution", "ddos"]
slug: "2025-03-04-v1-cybersecurity-news-summary"
ai_assisted: true
aliases:
  - "/cyber/2025/2025-03-04-v1-cybersecurity-news-summary/"
  - "/news/2025-03-04-v1-cybersecurity-news-summary/"
---

## **Top Stories**  

- **VMware Security Flaws Exploited in the Wild**
<!--more-->
  - **Summary:**
    - Broadcom has released urgent patches for three security vulnerabilities in VMware ESXi, Workstation, and Fusion products that are actively being exploited and can lead to code execution on the host and information disclosure. The attacker needs [administrative privileges inside a virtual machine](https://www.cve.org/CVERecord?id=CVE-2025-22224) first.
  - **MITRE ATT&CK Mapping:** 
    - **ID:** T1611 - "Escape to Host" - [link](https://attack.mitre.org/techniques/T1611/)
  - **Key actionable insights:**
    - Immediate deployment of the updates is crucial.
    - Network monitoring for anomalous behaviour is recommended to detect potential exploitations.
  - **Details, observations, and patterns:**
    - A Time-of-Check Time-of-Use (TOCTOU) vulnerability leads to an out-of-bounds write, highlighting the importance of race condition management.
  - **Reference sources:**
    - VMware Security Flaws Exploited in the Wild—Broadcom Releases Urgent Patches - [VMware Patch](https://thehackernews.com/2025/03/vmware-security-flaws-exploited-in.html)  

- **Researchers Link CACTUS Ransomware Tactics to Former Black Basta Affiliates**
  - **Summary:**
    - Researchers have discovered that threat actors using CACTUS and Black Basta ransomware share technology and tactics, specifically the BackConnect (BC) module for maintaining persistent access.
  - **MITRE ATT&CK Mapping:** 
    - **ID:** T1105 - "Ingress Tool Transfer" - [link](https://attack.mitre.org/techniques/T1105/)
  - **Key actionable insights:**
    - Enhance endpoint defences and audit power user accounts for unauthorised changes.
    - Regularly back up data and test restoration processes.
  - **Details, observations, and patterns:**
    - There's an increasing trend of ransomware affiliates transitioning between groups and reusing tactics, indicating a fluid and adaptive ransomware ecosystem.
  - **Reference sources:**
    - Researchers Link CACTUS Ransomware Tactics to Former Black Basta Affiliates - [Ransomware Report](https://thehackernews.com/2025/03/researchers-link-cactus-ransomware.html)  

- **New Eleven11Bot Botnet Infects 86,000 Devices for DDoS Attacks**
  - **Summary:**
    - A new botnet, Eleven11Bot, has compromised over 86,000 IoT devices, particularly IP cameras and NVRs, to facilitate DDoS attacks.
    - The size is disputed: on 5 March 2025, GreyNoise [revised its estimate to fewer than 5,000 devices](https://cybersecuritydive.com/news/eleven11bot-revised-downward-mirai/741923) and described it as a likely Mirai variant.
  - **MITRE ATT&CK Mapping:** 
    - **ID:** T1498 - "Network Denial of Service" - [link](https://attack.mitre.org/techniques/T1498/)
  - **Key actionable insights:**
    - Secure IoT devices through network segmentation and regular firmware updates.
    - Employ DDoS mitigation services to manage traffic surges.
  - **Details, observations, and patterns:**
    - This attack underscores the vulnerability of IoT devices due to weak default credentials and poor patch management.
  - **Reference sources:**
    - New Eleven11bot botnet infects 86,000 devices for DDoS attacks - [Botnet Incident](https://www.bleepingcomputer.com/news/security/new-eleven11bot-botnet-infects-86-000-devices-for-ddos-attacks/)  

---

## **Trends and Themes**  

- **Geopolitical Influences:** Continued nation-state activities are being observed, notably in the aerospace and critical infrastructure sectors, with campaigns such as Iranian-backed phishing attacks targeting U.A.E. entities.
- **Evolving Ransomware TTPs:** Ransomware groups continue to evolve and adapt, with growing patterns of technology reuse and affiliate transitions, indicating a robust underground economy.
- **IoT Vulnerabilities:** There is a pronounced trend in exploiting IoT devices due to insufficient security measures, necessitating industry-wide attention to IoT security standards and practices.

---

## **Highlighted Keywords**  

- **Zero-Day**
- **Ransomware**
- **Botnet**
- **IoT Security**
- **BackConnect Module**

---

## **Tags**

- CyberAttack
- Ransomware
- IoTSecurity
- RemoteCodeExecution
- DDoS

---

## **Articles**  

- CVE-2024-43639: Remote Code Execution in Microsoft Windows KDC Proxy [Read More](https://www.thezdi.com/blog/2025/3/3/cve-2024-43639)
- VMware Security Flaws Exploited in the Wild—Broadcom Releases Urgent Patches [Read More](https://thehackernews.com/2025/03/vmware-security-flaws-exploited-in.html)
- Researchers Link CACTUS Ransomware Tactics to Former Black Basta Affiliates [Read More](https://thehackernews.com/2025/03/researchers-link-cactus-ransomware.html)
- New Eleven11Bot Botnet Infects 86,000 Devices for DDoS Attacks [Read More](https://www.bleepingcomputer.com/news/security/new-eleven11bot-botnet-infects-86-000-devices-for-ddos-attacks/)

---

Happy learning,

[Antonio Feijao UK](https://www.antoniofeijao.com/)
