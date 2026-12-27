---
title: "List all AWS VPCs or subnets with their tags and list them using jq"
description: "AWS CLI and jq examples to list VPCs and subnets with tags for inventory and infrastructure visibility."
date: 2024-05-29
lastmod: 2026-12-27
topics: [aws]
tags: ["aws", "ec2", "describe", "vpcs", "subnets", "tags", "jq"]
aliases:
  - "/blog/2024/05/29/aws-cli-aws-ec2-describe-vpcs-and-subnets-with-tags/"
  - "/aws/ec2/describe/list-all-aws-vpcs-or-subnets-with-theirs-tags-and-list-them-using-jquery/"
---

Example AWS CLI commands, with the output formatted using [jq](https://jqlang.github.io/jq/).

This command lists all AWS VPCs within the account with their `VpcId`, `CidrBlock` and their `Tags`, one line per tag.
<!--more-->

The `?` in `.Tags[]?` stops `jq` from failing when a VPC or subnet has no tags. In the first two commands, a VPC without a matching tag is left out of the output. The commands that show the `Name` tag print `no name` instead, so nothing is missed.

```bash

aws ec2 describe-vpcs | jq -r '.Vpcs[] | "\(.VpcId) \t \(.CidrBlock) \t \(.Tags[]?)" '

```

It is also possible to "select" a specific tag.

```bash
aws ec2 describe-vpcs | jq -r '.Vpcs[] | "\(.VpcId) \t \(.CidrBlock) \t \(.Tags[]? | select(.Key == "Application") | .Value)" '

```

For example, select the VPC name and sort by VPC name.

```bash
aws ec2 describe-vpcs | jq -r '.Vpcs[] | "\(.VpcId) \t \(.CidrBlock) \t \([.Tags[]? | select(.Key == "Name") | .Value][0] // "no name")" ' | sort -k3
```

Documentation: <https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/describe-vpcs.html>

---

List all subnets with the `.key`, `.value` data that I picked.

The `sort -nk5` at the end puts the subnet with the least number of available IPs at the top, taken from `.AvailableIpAddressCount`.

```bash
aws ec2 describe-subnets | jq -r '.Subnets[] | "\(.AvailabilityZone); \(.AvailabilityZoneId); \(.VpcId); \(.CidrBlock); \t \(.AvailableIpAddressCount); \t \([.Tags[]? | select(.Key == "Name") | .Value][0] // "no name")  "  ' | sort -nk5
```

Documentation: <https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/describe-subnets.html>

---

Next, why not rotate through other AWS accounts in the Org if you have them?! and rotate through regions?! :)

I have been there, done that, so I leave the challenge for you :)

---

Happy learning,

[Antonio Feijao UK](https://www.antoniofeijao.com/)
