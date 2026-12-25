---
date: 2022-10-26
title: "AWS Organisation get only the account name from the account id"
description: "Boto3 snippet for AWS Organizations to retrieve account name details from account identifiers."
categories: ["AWS", "boto3", "Organizations"]
tags:       ["script", "python", "organizations", "aws"]
topic: aws
redirect_from:
  - "/aws/boto3/organizations/aws-organisation-get-only-the-account-name-from-the-account-id/"
---

AWS Organisation get only the account name from the account id

```python
import boto3

organizations = boto3.client('organizations')

organizations.describe_account(AccountId='123456789012')

account_name = organizations.describe_account(AccountId='123456789012')['Account']['Name']

print(account_name)
```
source: <https://boto3.amazonaws.com/v1/documentation/api/latest/reference/services/organizations.html#Organizations.Client.describe_account>
