---
title: "Filter files with aws s3 sync include and exclude"
date: 2019-01-31
categories:
    - AWS
    - Linux
tags:
    - aws
    - linux
    - s3
    - bash
description: "AWS S3 sync examples demonstrating include and exclude filters for selective file transfer, plus a quick presign command reference."
topic: aws
redirect_from:
  - "/aws/linux/s3-copy-sync-filter-files/"
---

S3 cp sync exclude include


`aws s3 sync /var/log/ s3://{MYBUCKET-NAME}/ --recursive --exclude "*" --include "{MY-log-files-name}*"`

`aws s3 sync /var/log/ s3://{MYBUCKET-NAME}/ --exclude "*" --include "{MY-log-files-name}*"`




to work on another blog post

`aws s3 presign s3://path-to-file`

`aws s3 help presign`
