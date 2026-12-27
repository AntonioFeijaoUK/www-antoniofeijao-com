---
title: "AWS S3 PutObject automatically creates an S3 presigned URL and emails the link via SNS topic"
description: "AWS Lambda workflow triggered by S3 uploads to generate presigned URLs and send notification links via SNS."
date: 2022-06-30
lastmod: 2026-12-25
topics: [aws]
tags: ["aws", "s3", "lambda", "sns", "automation", "security", "file-sharing"]
aliases:
  - "/blog/2022/06/30/aws-s3-and-lambda-create-s3-presigned-url-and-emails-link-via-sns-topic/"
  - "/aws/s3/lambda/aws-s3-putobject-automatically-creates-a-s3-presigned-url-and-emails-the-link-via-sns-topic/"
---

Sample Lambda function that runs based on an `S3 event trigger` on `s3:ObjectCreated`.

**UPDATE**

Uploading objects greater than 16MB requires the additional event trigger of `s3:ObjectCreated:CompleteMultipartUpload`.

> Kudos to AWS Support for helping me with the troubleshooting.


1) SNS topic with email, text message (SMS), ... subscribers.

2) Create S3 event trigger with the Lambda function as a target

![s3-object-created-trigger-lambda-and-sns-notification](/assets/images/s3-object-created-trigger-lambda-and-sns-notification.webp "s3-object-created-trigger-lambda-and-sns-notification")

S3 events for:

* `s3:ObjectCreated:Put`

* `s3:ObjectCreated:CompleteMultipartUpload`


3) Target a Lambda function to run the logic below

![lambda sample code for s3 presign url](/assets/images/lambda-sample-code-s3presign-url-and-sns.webp)

* DISCLAIMER >> `Use at your own responsibility.` <<

## Sample Lambda code

<script src="https://gist.github.com/AntonioFeijaoUK/c1c9649d8ce49927aa0a4454262a607f.js"></script>


---

## UPDATE and other details

Uploading objects greater than 16MB requires the additional event trigger of `s3:ObjectCreated:CompleteMultipartUpload`.

> Kudos to AWS Support for helping me with the troubleshooting.

S3 event triggers for:

* `s3:ObjectCreated:Put`

* `s3:ObjectCreated:CompleteMultipartUpload`

Objects greater than `16MB` are getting uploaded as `Multipart` uploads. The threshold depends on the client: the AWS CLI, for example, [switches to multipart at 8MB by default](https://docs.aws.amazon.com/cli/latest/topic/s3-config.html).

> Multipart upload allows us to upload a single object as a set of parts.
> Each part is a contiguous portion of the object's data.



S3 bucket event `s3:ObjectCreated:Put` provides notification when an object is created by an HTTP PUT operation.

S3 bucket event `s3:ObjectCreated:CompleteMultipartUpload` provides notification for an object which was created by the completion of a `S3 multi-part upload`.


Documentation

* `Multipart` upload - <https://docs.aws.amazon.com/AmazonS3/latest/userguide/mpuoverview.html>

* <https://aws.amazon.com/blogs/aws/s3-event-notification/>

* <https://docs.aws.amazon.com/AmazonS3/latest/userguide/enable-event-notifications.html>

> A presigned URL works for anyone who has the link until it expires, so keep the expiry short. When a Lambda function creates it, it also stops working when the temporary credentials of the Lambda role expire. See [the S3 documentation](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-presigned-url.html).

Happy learning

Antonio Feijao
