---
title: "Safely Upgrading Bitcoin Core on a Raspberry Pi 5 (v27.0 → v30.0)"
description: "Step-by-step guide to upgrade Bitcoin Core on Raspberry Pi from v27.0 to v30.0 using GPG signature checks, SHA256 verification, secure install, and health validation."
date: 2025-10-15
lastmod: 2026-12-25
topics: [bitcoin]
tags: ["bitcoin", "raspberry-pi", "bitcoin-node"]
aliases:
  - "/blog/2025/10/15/safely-upgrading-bitcoin-core-on-a-raspberry-pi-5/"
  - "/bitcoin/raspberry-pi/safely-upgrading-bitcoin-core-on-a-raspberry-pi-5-v270--v300/"
---

Maintaining a Bitcoin node is both a responsibility and a privilege.  
For security-conscious operators—particularly those running full nodes on Raspberry Pi—upgrading Bitcoin Core demands precision, verification, and adherence to cryptographic trust.  

This concise guide outlines the **safe, auditable procedure** for upgrading your Bitcoin Core node while ensuring full operational integrity.

> [!WARNING]
> Update, December 2026: do not install v30.0 now. Versions 30.0 and 30.1 have a [wallet migration bug](https://bitcoincore.org/en/2026/01/05/wallet-migration-bug/) that, in rare cases, can delete wallet files, and their binaries were removed from bitcoincore.org. It was fixed in v30.2. Follow the same steps with the current release from the [download page](https://bitcoincore.org/en/download/), replacing `30.0` in the commands.

---

## Why Upgrading Matters

Each Bitcoin Core release introduces performance improvements, consensus safety refinements, and peer-to-peer network hardening.  
Skipping upgrades exposes nodes to known vulnerabilities, deprecated RPCs, or network divergence.  

The guiding principle: *verify everything, trust nothing implicitly.*
<!--more-->

---

## Prerequisites

Before proceeding, ensure:
- You are running a **64-bit Raspberry Pi OS**.
- Your node is currently healthy (`bitcoin-cli getblockchaininfo` returns a `"verificationprogress"` above 0.9999).
- Adequate free space exists on the data partition.
- You have administrative privileges (`sudo`).
- `gpg` and `git` are installed (Step 3), and `jq` for the health checks (Step 6).
- Any wallet on the node is backed up. From v30.0, legacy (Berkeley DB) wallets can no longer be loaded and must be migrated to descriptor wallets with the `migratewallet` RPC.

Optional but recommended:
- External SSD storage for the blockchain.

---

## Step 1: Gracefully Stop the Node

Stop the daemon to preserve database consistency:

```bash
bitcoin-cli stop
```

Wait until the process fully terminates (`pgrep bitcoind` should return nothing).

---

## Step 2: Download the Official Release

Retrieve the **ARM64** binaries from the official Bitcoin Core website:

```bash
wget https://bitcoincore.org/bin/bitcoin-core-30.0/bitcoin-30.0-aarch64-linux-gnu.tar.gz
wget https://bitcoincore.org/bin/bitcoin-core-30.0/SHA256SUMS
wget https://bitcoincore.org/bin/bitcoin-core-30.0/SHA256SUMS.asc
```

Reference:  
[https://bitcoincore.org/en/download/](https://bitcoincore.org/en/download/)

---

## Step 3: Verify Authenticity and Integrity

Import and refresh the developer signing keys:

```bash
git clone https://github.com/bitcoin-core/guix.sigs
gpg --import guix.sigs/builder-keys/*
gpg --keyserver hkps://keys.openpgp.org --refresh-keys
```

Then verify the release signatures:

```bash
gpg --verify SHA256SUMS.asc
sha256sum --ignore-missing --check SHA256SUMS
```

Only proceed if verification reports **“Good signature”** from builders you trust, and the checksum line for your download ends in `OK`.

GPG also warns that the keys are not certified with a trusted signature. That is expected until you check the key fingerprints yourself and mark them as trusted.

References:  
- [Bitcoin Core Linux verification instructions](https://bitcoincore.org/en/download/)  
- [Bitcoin Core Guix signatures repository](https://github.com/bitcoin-core/guix.sigs)

---

## Step 4: Extract and Install

Extract the verified binaries:

```bash
tar -xvf bitcoin-30.0-aarch64-linux-gnu.tar.gz
```

Install securely into `/usr/local/bin`:

```bash
sudo install -m 0755 -o root -g root -t /usr/local/bin bitcoin-30.0/bin/*
```

This sets the correct ownership and permissions in one step, and replaces the old files instead of writing over them, so it is preferable to a simple `cp`.

---

## Step 5: Restart and Verify

Start the daemon:

```bash
bitcoind -daemon
```

Confirm the installed version:

```bash
bitcoin-cli --version
```

The first line should be:

```
Bitcoin Core RPC client version v30.0.0
```

This is the version of the client binary. To confirm the version of the running node, check `subversion` in the output of `bitcoin-cli getnetworkinfo`.

---

## Step 6: Validate Node Health

Use the following RPC checks to confirm stability and synchronisation:

```bash
bitcoin-cli getblockchaininfo
bitcoin-cli getpeerinfo | jq '. | length'
bitcoin-cli getnetworkinfo
bitcoin-cli uptime
bitcoin-cli getmempoolinfo
bitcoin-cli getblockcount
```

Key indicators of health:
- `"verificationprogress"` ≈ 1.0  
- Active peers ≥ 8  
- Increasing `getblockcount` values over time  
- No errors in `~/.bitcoin/debug.log`

---

## Optional: Create a Health-Check Script

For convenience, create a script such as `/usr/local/bin/bitcoin-status.sh`:

```bash
#!/bin/bash
echo "Bitcoin Node Status - $(date)"
bitcoin-cli getblockchaininfo | jq '{blockcount: .blocks, sync: .verificationprogress}'
bitcoin-cli getnetworkinfo | jq '{version: .version, peers: .connections}'
bitcoin-cli uptime
```

Make it executable with `chmod +x`.

---

## Security Notes

- Never install from unofficial mirrors or Snap packages unless you verify maintainers’ trust chains.
- Always validate signatures—never trust checksums alone.
- Keep GPG keys refreshed to detect revoked or replaced keys.
- Avoid automatic upgrade scripts that skip cryptographic verification.

---

## Conclusion

A Bitcoin node’s integrity rests on disciplined operational hygiene.  
By verifying signatures, ensuring correct permissions, and performing cryptographically sound upgrades, you contribute to the network’s resilience while maintaining personal sovereignty over your infrastructure.

In essence:  
**A secure node is a verified node.**

---

### References

- [Bitcoin Core Official Downloads](https://bitcoincore.org/en/download/)
- [Bitcoin Core Guix Signatures](https://github.com/bitcoin-core/guix.sigs)
- [Bitcoin Developer RPC Reference](https://developer.bitcoin.org/reference/rpc/index.html)
- [RaspiBolt: Bitcoin Client Guide](https://raspibolt.org/guide/bitcoin/bitcoin-client.html)

and to check online for the latest blocks - <https://www.blockchain.com/explorer/blocks/btc?page=1>

---

Happy learning,

[Antonio Feijao UK](https://www.antoniofeijao.com/)
