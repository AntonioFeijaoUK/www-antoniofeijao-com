---
title: "AWS Organizations: get only the account name from the account ID"
description: "Boto3 snippet for AWS Organizations to retrieve account name details from account identifiers."
date: 2022-10-26
topics: [aws]
tags: ["aws", "boto3", "organizations", "script", "python"]
aliases:
  - "/blog/2022/10/26/aws-organizations-boto3-get-account-name/"
  - "/aws/boto3/organizations/aws-organisation-get-only-the-account-name-from-the-account-id/"
---

AWS Organizations: get only the account name from the account ID.

```python
import boto3

organizations = boto3.client('organizations')

organizations.describe_account(AccountId='123456789012')

account_name = organizations.describe_account(AccountId='123456789012')['Account']['Name']

print(account_name)
```

Source: <https://boto3.amazonaws.com/v1/documentation/api/latest/reference/services/organizations.html#Organizations.Client.describe_account>
