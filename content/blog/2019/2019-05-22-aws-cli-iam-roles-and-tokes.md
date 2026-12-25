---
title: "Assume an IAM role and export its temporary credentials"
description: "AWS STS assume-role command example that converts temporary credentials into exportable environment variables for CLI sessions and automation use."
date: 2019-05-22
lastmod: 2026-12-25
topics: [aws]
tags: ["aws", "security", "linux", "authentication"]
aliases:
  - "/blog/2019/05/22/aws-cli-iam-roles-and-tokes/"
  - "/aws/security/linux/aws-cli-iam-roles-and-tokes/"
---

AWS CLI, IAM roles and tokens.

This prints the temporary credentials and also saves them in `credentials.properties`, in plain text. Load them with `source credentials.properties`, delete the file afterwards, and never commit it.

```bash

aws sts assume-role --role-arn arn:aws:iam::ACCOUNT-NUMBER:role/ROLE-NAME --role-session-name "RoleSession1" | \
sed 's/[," :]//g;s/AccessKeyId/export AWS_ACCESS_KEY_ID=/;s/SessionToken/export AWS_SESSION_TOKEN=/;s/SecretAccessKey/export AWS_SECRET_ACCESS_KEY=/' | \
grep 'export' | \
tee credentials.properties

export AWS_ACCESS_KEY_ID=xxxxxxxxxxx
export AWS_SESSION_TOKEN=xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
export AWS_SECRET_ACCESS_KEY=xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx

```
