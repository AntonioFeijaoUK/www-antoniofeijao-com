---
title: "aws sts decode-authorization-message"
description: "AWS STS decode-authorization-message usage with jq-based output cleanup to make permission error diagnostics easier to interpret."
date: 2024-01-17
lastmod: 2026-12-25
topics: [aws]
tags: ["aws", "sts", "decode-authorization-message", "cli"]
aliases:
  - "/blog/2024/01/17/aws-sts-decode-authorization-message/"
  - "/aws/sts/decode-authorization-message/aws-sts-decode-authorization-message/"
---

Decoding the `aws sts decode-authorization-message`

I included `jq` and `tr` commands to "clean up" and make the decoded message easier to read.
<!--more-->

Note:
- One of the commands is [`jq`](https://jqlang.org/), a command-line JSON processor, which doesn't come installed by default on some operating systems, so you might need to install it.
- You need the STS permission to decode the message - `sts:DecodeAuthorizationMessage`

* **TIP** - I added the message to a variable, which makes it easier to read the command `aws sts decode-authorization-message`

```bash
enc_message="akjhkajshdkjahsdkjhakjshdais8duas8d7a98sd7a9s87da....example...." #replace with your encoded message

aws sts decode-authorization-message --encoded-message "${enc_message}" | jq '.DecodedMessage' | tr -d '\\' | tr ',' '\n'
```

The decoded message is itself JSON, so `jq` can also parse and indent it without `tr`:

```bash
aws sts decode-authorization-message --encoded-message "${enc_message}" | jq -r '.DecodedMessage | fromjson'
```

Further reading from the AWS documentation:

* <https://awscli.amazonaws.com/v2/documentation/api/latest/reference/sts/decode-authorization-message.html>
* <https://docs.aws.amazon.com/STS/latest/APIReference/API_DecodeAuthorizationMessage.html>
* <https://boto3.amazonaws.com/v1/documentation/api/latest/reference/services/sts/client/decode_authorization_message.html>
* <https://repost.aws/knowledge-center/backup-decode-encoded-error>

---

Happy learning,

[Antonio Feijao UK](https://www.antoniofeijao.com/)
