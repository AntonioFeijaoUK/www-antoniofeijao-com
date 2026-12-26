---
title: "AWS SSM documents and SSM start-session command to ssh directly to an instance without using the ssh keys"
description: "AWS SSM start-session and document usage notes for instance access without SSH keys, with supporting CLI query examples."
date: 2023-01-30
lastmod: 2026-12-25
topics: [aws]
tags: ["aws", "ssm", "session", "ssh", "networking", "remote-session"]
aliases:
  - "/blog/2023/01/30/aws-ssm-start-session-and-ssm-documents/"
  - "/aws/ssm/session/aws-ssm-documents-and-ssm-session-start-command-to-ssh-directly-to-an-instance-without-using-the-ssh-keys/"
---

Assuming you have a role with the necessary permissions, you can list each instance's `InstanceId` and its `Name` tag, if present, within the region you define.

## aws-ec2-list-all-ec2-instance-and-their-tag-name

```bash
for instance in $(aws ec2 describe-instances | jq -r '.Reservations[].Instances[].InstanceId' ); do
    echo "${instance} : $(aws ec2 describe-instances --instance-ids ${instance} | jq '.Reservations[].Instances[].Tags[]? | select(.Key == "Name")|.Value') "
done
```

> (*"ping me" if you know how to simplify the above command with the native `--query` from the AWS CLI*)

Then you can run various [AWS Systems Manager documents (SSM document)](https://docs.aws.amazon.com/systems-manager/latest/userguide/sysman-ssm-docs.html) against one or more "target" instances.

Docs here - <https://docs.aws.amazon.com/systems-manager/latest/userguide/sysman-ssm-docs.html>

---

## aws-ssm-list-documents-example

If you prefer the `AWS CLI`, you can list available documents.

```bash
aws ssm list-documents
```

Docs here - <https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm/list-documents.html>

---

## example-using-aws-ssm-start-session

Docs here - <https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm/start-session.html>

You need the [Session Manager plugin](https://docs.aws.amazon.com/systems-manager/latest/userguide/session-manager-working-with-install-plugin.html) on your local machine, and the instance must be managed by Systems Manager.

```bash
aws ssm start-session --target i-123456789012
```

---

## by-antonio-feijao-uk

Thank you for your time and happy learning,

[Antonio Feijao](https://www.antoniofeijao.com)
