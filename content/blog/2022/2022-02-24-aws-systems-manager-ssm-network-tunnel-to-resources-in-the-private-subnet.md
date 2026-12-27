---
title: "AWS Systems Manager Port Forwarding to Private Subnet Resources"
description: "AWS Systems Manager tunnelling guide for accessing private subnet resources securely from local machines without direct network exposure."
date: 2022-02-24
lastmod: 2026-12-25
topics: [aws]
tags: ["aws", "ssm", "networking", "tunnel", "security", "linux"]
aliases:
  - "/blog/2022/02/24/aws-systems-manager-ssm-network-tunnel-to-resources-in-the-private-subnet/"
  - "/aws/ssm/networking/aws-systems-manager-or-aws-ssm-to-create-a-private-networking-tunnel-to-resources-in-the-private-subnet/"
---

Use AWS Systems Manager (AWS SSM) to create a private networking tunnel to resources in the private subnet.

**Prerequisites**

You need the AWS CLI and the Session Manager plugin installed on your laptop/desktop - documentation here <https://docs.aws.amazon.com/systems-manager/latest/userguide/session-manager-working-with-install-plugin.html>

The instance needs the AWS SSM agent running - documentation here <https://docs.aws.amazon.com/systems-manager/latest/userguide/ssm-agent.html>

## AWS SSM create a tunnel to Linux instance in an AWS private subnet

1) Assume a role in the account

2) Get the instance ID you want to tunnel to

3) Start a session with AWS SSM

Sample commands for creating a tunnel to the instance on port 22 and my PC/laptop localhost on port 5222

```bash
# Using a variable, so easier to reuse the command

instance_id="i-Xxxxxx"


# Sample command for creating a tunnel to the instance on port 22 and my PC/laptop localhost on port 5222

aws ssm start-session --target ${instance_id} \
    --document-name AWS-StartPortForwardingSession \
    --parameters portNumber="22",localPortNumber="5222" \
    --region eu-west-2
```

After creating the tunnel to the instance, you still need a valid ssh key to `ssh` into the ec2 instance.

Via SSM in the console, you could add your public key to the `authorized_keys` file - here is another website explaining that <https://www.ssh.com/academy/ssh/authorized-keys-file>

----


## Example using AWS SSM to create a private networking tunnel for remote desktop to a Windows instance in a private subnet

Sample command for creating a tunnel to the instance on port 3389 and my PC/laptop localhost on port 5222

Same steps 1) and 2) as above

3) Create the tunnel with the RDP port as the destination `portNumber`

```bash
# Using a variable, so easier to reuse the command

instance_id="i-Xxxxxx"


# Sample command for creating a tunnel to the instance on port 3389 and my PC/laptop localhost on port 5222

aws ssm start-session --target ${instance_id} \
    --document-name AWS-StartPortForwardingSession \
    --parameters portNumber="3389",localPortNumber="5222" \
    --region eu-west-2
```

Now, using your favourite remote desktop application, you can RDP to `localhost:5222` which will be tunnelled to the Windows instance in the private subnet on port 3389.

----

## Additional documentation

* "Port Forwarding Using AWS System Manager Session Manager"

<https://aws.amazon.com/blogs/aws/new-port-forwarding-using-aws-system-manager-sessions-manager/>


* "... Tunnel through AWS Systems Manager to access my private VPC resources"

<https://aws.amazon.com/premiumsupport/knowledge-center/systems-manager-ssh-vpc-resources/>
