---
title: "Find all EC2 instances in every AWS region with the CLI"
description: "AWS CLI loop script to enumerate EC2 instances across all regions with account owner, availability zone, VPC, instance type, and state."
date: 2019-05-22
topics: [aws]
tags: ["aws", "linux", "ec2", "command-line"]
aliases:
  - "/blog/2019/05/22/aws-cli-find-all-instances-in-all-regions/"
  - "/aws/linux/aws-cli-find-all-instances-in-all-regions/"
---

Lists all EC2 instances in all regions, including the account owner, Availability Zone, VPC ID, instance ID, instance type and state.

```bash

for region in `aws ec2 describe-regions --output text | cut -f4`; do
    echo -e "\nInstances in: '$region':";
    aws ec2 describe-instances --query 'Reservations[*].Instances[*].[NetworkInterfaces[0].OwnerId, Placement.AvailabilityZone, VpcId, InstanceId, InstanceType, State.Name]' --output text --region ${region};
done;

```
