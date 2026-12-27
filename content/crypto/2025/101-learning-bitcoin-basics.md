---
title: "Bitcoin Basics and Advanced Node Operations"
description: "Bitcoin keys, addresses and transactions, running a Bitcoin Core node safely, offline signing, and how tokens work on a blockchain."
date: 2025-03-01
lastmod: 2026-12-27
aliases:
  - "/crypto/2025/101-learning-bitcoin-basics/"
---

This document provides an overview of Bitcoin’s fundamentals, cryptographic underpinnings, running your own full node, configuring Bitcoin Core (including the `bitcoin.conf` file), transaction signing (including offline signing), and an explanation of tokens and multi-currency concepts on Bitcoin.

Each section includes links to reliable sources for further reading.

---

## 1. Bitcoin Fundamentals

### 1.1. Decentralised Digital Currency

- **Blockchain & Decentralisation:**  
  Bitcoin operates on a distributed ledger (blockchain) where each block contains a list of transactions. Every node in the network verifies these transactions independently.
  
- **Peer-to-Peer (P2P) Network:**  
  Nodes communicate directly (typically over TCP, using port 8333 for mainnet) to propagate transactions and blocks.  
  *For more details, see [Bitcoin.org – How Bitcoin Works](https://bitcoin.org/en/how-it-works).*

### 1.2. Asymmetric Cryptography in Bitcoin

- **Private and Public Keys:**  
  - A **private key** is a large random number kept secret—similar to an SSH private key.
  - A **public key** is derived from the private key using elliptic curve multiplication (specifically the secp256k1 curve).
  - A legacy **Bitcoin address** (P2PKH, starting with `1`) is produced by hashing the public key (using SHA-256 followed by RIPEMD-160), then encoding it in Base58Check. Newer SegWit and Taproot addresses (starting with `bc1`) use Bech32 or Bech32m encoding instead.

- **Digital Signatures:**  
  Transactions are signed using the private key; the signature is verified with the public key, ensuring authenticity and integrity.  
  *Learn more at [Bitcoin Developer Guide – Transactions](https://developer.bitcoin.org/devguide/transactions.html).*

---

## 2. Creating Your Own Bitcoin Address

### 2.1. Key Generation Process

- **Concept:**  
  Similar to creating an SSH key pair, you generate a random private key, derive the corresponding public key, and then generate a Bitcoin address.

### 2.2. Example Code (Python)

```python
import os, hashlib, ecdsa, base58

# Generate a random 32-byte private key
private_key = os.urandom(32)

# Generate the signing key using secp256k1 curve
sk = ecdsa.SigningKey.from_string(private_key, curve=ecdsa.SECP256k1)
vk = sk.get_verifying_key()
public_key = b'\x04' + vk.to_string()  # Uncompressed public key format

# Generate a legacy (P2PKH) Bitcoin address
sha256_bpk = hashlib.sha256(public_key).digest()
ripemd160_bpk = hashlib.new('ripemd160', sha256_bpk).digest()
network_byte = b'\x00' + ripemd160_bpk  # 0x00 is the version byte for mainnet
checksum = hashlib.sha256(hashlib.sha256(network_byte).digest()).digest()[:4]
binary_address = network_byte + checksum
address = base58.b58encode(binary_address)
print("Bitcoin Address:", address.decode())
```
*This script demonstrates key generation and address creation.*

> [!WARNING]
> This is for learning only. The script never saves the private key, so any bitcoin sent to the address it prints is lost for good. The [`ecdsa` library](https://github.com/tlsfuzzer/python-ecdsa#security) also says that it should not be used in production. For real funds, use a well-reviewed wallet or a hardware wallet, keep an offline backup of the seed phrase, and never share it or type it into a website.

---

## 3. Running Your Own Bitcoin Full Node

### 3.1. What Is a Full Node?

- **Definition:**  
  A full node downloads and verifies the entire Bitcoin blockchain, enforcing all consensus rules.

- **Benefits:**
  - **Autonomy:** Independent verification of transactions and blocks.
  - **Privacy & Security:** No reliance on third-party services to query transaction data.
  - **Network Health:** Contributes to the decentralisation and resilience of the network.

### 3.2. Setting Up Bitcoin Core on Linux

#### Hardware & Environment Considerations

- **Requirements:**  
  - Adequate disk space (the blockchain is hundreds of gigabytes; consider a pruned node if necessary).
  - A stable internet connection.
  - A secure and hardened Linux system.

#### Installation Steps

1. **Download & Verify Bitcoin Core:**  
   Get the latest release from the [Bitcoin Core official website](https://bitcoincore.org/en/download/). Verify the signature for authenticity, using [builder keys](https://github.com/bitcoin-core/guix.sigs/tree/main/builder-keys) that you have imported and trust:

   ```bash
   gpg --verify SHA256SUMS.asc SHA256SUMS
   sha256sum --ignore-missing --check SHA256SUMS
   ```

2. **Install Bitcoin Core:**  

   Only continue if both checks pass. Replace `<version>` with the release that you downloaded:

   ```bash
   tar -xzf bitcoin-<version>-x86_64-linux-gnu.tar.gz
   sudo install -m 0755 -o root -g root -t /usr/local/bin bitcoin-<version>/bin/*
   ```

3. **Configure Your Node:**  

   Create or edit `~/.bitcoin/bitcoin.conf` (see next section for details).

4. **Start the Node:**  

   ```bash
   bitcoind -daemon
   ```
   Verify synchronisation:
   ```bash
   bitcoin-cli getblockchaininfo
   ```

*More details available in the [Bitcoin Core Documentation](https://bitcoincore.org/en/doc/).*

---

## 4. Configuring bitcoin.conf

### 4.1. Essential Configuration Options

```
server=1
daemon=1
txindex=1
rpcallowip=127.0.0.1
rpcport=8332
```

- **RPC authentication**: By default, `bitcoin-cli` run by the same user authenticates with a `.cookie` file that the node creates at each start, so no password is needed. For external applications, generate an `rpcauth=` line with the [`rpcauth.py` script](https://github.com/bitcoin/bitcoin/tree/master/share/rpcauth). Avoid `rpcuser` and `rpcpassword`, which store the password in plain text. Never expose the RPC port to the internet.
- **`txindex=1`**: Maintains an index of all transactions, so that `getrawtransaction` can look up any of them. It needs extra disk space and does not work with a pruned node.

*For more, refer to the [Bitcoin Core Configuration Documentation](https://bitcoincore.org/en/doc/).*

---

## 5. Creating and Signing Transactions

### 5.1. Offline Signing Workflow

> [!WARNING]
> Practise on `signet` first. In a raw transaction, any input value that you do not send to an output, including your own change address, is paid to miners as the fee. A private key typed on the command line can also stay in the shell history. For real funds, prefer the PSBT workflow in the [Bitcoin Core offline signing tutorial](https://github.com/bitcoin/bitcoin/blob/master/doc/offline-signing-tutorial.md), which keeps the keys in an encrypted offline wallet.

1. **Create a Raw Transaction (Online):**

   ```bash
   bitcoin-cli createrawtransaction '[{"txid":"<UTXO_txid>", "vout":<index>}]' '{"<destination_address>":<amount>, "<your_change_address>":<change_amount>}'
   ```

2. **Sign the Transaction (Offline):**

   The offline machine cannot look up the UTXO, so give it the details of the output being spent:

   ```bash
   bitcoin-cli signrawtransactionwithkey <unsigned_tx_hex> '["<your_private_key>"]' '[{"txid":"<UTXO_txid>", "vout":<index>, "scriptPubKey":"<scriptPubKey_hex>", "amount":<UTXO_amount>}]'
   ```

3. **Broadcast the Signed Transaction (Online):**

   ```bash
   bitcoin-cli sendrawtransaction <signed_tx_hex>
   ```

---

## 6. Understanding Tokens and Multi-Currency Concepts

### 6.1. Bitcoin’s Native Model

- **Single Asset (BTC):**  
  Bitcoin addresses natively hold BTC represented as UTXOs. The blockchain itself does not differentiate between multiple tokens or currencies.

### 6.2. Tokens via Additional Protocols

- **Colored Coins & Omni Layer:**  
  Protocols like Colored Coins and Omni Layer allow extra data (metadata) to be embedded in Bitcoin transactions. Colored Coins “colours” some satoshis to represent other assets, while Omni Layer records token transfers in the embedded data, usually in an `OP_RETURN` output.  
  *More details: [Omni Layer Specification](https://github.com/OmniLayer/spec).*

### 6.3. Multi-Token Blockchains

- **Ethereum Example:**  
  Blockchains with smart contracts (e.g., Ethereum) support multiple tokens (ERC-20, ERC-721, etc.) on a single address.  
  In these ecosystems, the address’s balance for various tokens is tracked by smart contracts rather than the blockchain protocol itself.

*For more insight, check out the [Ethereum Whitepaper](https://ethereum.org/en/whitepaper/).*

---

## 7. Additional Resources

- [Bitcoin.org – How Bitcoin Works](https://bitcoin.org/en/how-it-works)
- [Bitcoin Developer Guide](https://developer.bitcoin.org/devguide/)
- [Bitcoin Core Documentation](https://bitcoincore.org/en/doc/)
- [Omni Layer GitHub Repository](https://github.com/OmniLayer/spec)
- [Ethereum Whitepaper](https://ethereum.org/en/whitepaper/)

---

## Conclusion

By leveraging your expertise in cybersecurity, Linux, and networking, you can confidently manage Bitcoin’s cryptographic model—from generating your own private key and Bitcoin address to running a full node and securely signing transactions offline. Understanding the `bitcoin.conf` file and RPC configuration further empowers you to operate a self-reliant, secure Bitcoin environment. Additionally, knowing how Bitcoin handles tokens through external protocols or comparing it with multi-token platforms like Ethereum provides valuable context for exploring broader blockchain applications.

Refer to the linked sources for deeper dives into each topic, and reach out with any further questions.

---

Happy learning,
[Antonio Feijao UK](https://www.antoniofeijao.com/)
