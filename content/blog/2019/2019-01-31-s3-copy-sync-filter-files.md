---
title: "Filter files with aws s3 sync include and exclude"
description: "AWS S3 sync examples demonstrating include and exclude filters for selective file transfer, plus a quick presign command reference."
date: 2019-01-31
lastmod: 2026-12-25
topics: [aws]
tags: ["aws", "linux", "s3", "bash"]
aliases:
  - "/blog/2019/01/31/s3-copy-sync-filter-files/"
  - "/aws/linux/s3-copy-sync-filter-files/"
---

S3 `cp` and `sync` with `--exclude` and `--include`. `cp` needs `--recursive` to copy a folder; `sync` is always recursive and does not accept that option.

`aws s3 cp /var/log/ s3://{MYBUCKET-NAME}/ --recursive --exclude "*" --include "{MY-log-files-name}*"`

`aws s3 sync /var/log/ s3://{MYBUCKET-NAME}/ --exclude "*" --include "{MY-log-files-name}*"`

To work on in another blog post:

`aws s3 presign s3://{MYBUCKET-NAME}/path-to-file`

`aws s3 presign help`
