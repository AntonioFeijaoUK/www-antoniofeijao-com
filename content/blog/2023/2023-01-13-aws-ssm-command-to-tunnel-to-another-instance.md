---
title: "AWS SSM command to tunnel proxy network traffic to another remote instance"
description: "AWS SSM port-forwarding command examples to proxy traffic through one instance and securely reach internal remote services."
date: 2023-01-13
lastmod: 2026-12-25
topics: [aws]
tags: ["aws", "ssm", "tunnel", "proxy", "networking"]
aliases:
  - "/blog/2023/01/13/aws-ssm-command-to-tunnel-to-another-instance/"
  - "/aws/ssm/tunnel/aws-ssm-command-to-tunnel-proxy-network-traffic-to-another-remote-instance/"
---

If you have access to an instance (server, virtual machine) in `AWS`,  

and this instance can access other applications,  

you can use this machine to `proxy` traffic from your local laptop (desktop or server) to the specified host.

## requirements

Your local laptop needs the AWS CLI with the [Session Manager plugin](https://docs.aws.amazon.com/systems-manager/latest/userguide/session-manager-working-with-install-plugin.html), and credentials that allow `ssm:StartSession` - an `AWS STS` role or temporary token.

The instance needs SSM Agent version 3.1.1374.0 or later.

Your local laptop connects to the instance in AWS, which then forwards the traffic to the `host` specified in the command.

If you do not specify the remote `host`, you will be connected to a local port on your AWS instance.

This gives the user access to anything that the instance can reach, so limit who can start sessions, on which instances and with which SSM documents.

## example

For example, adjust as needed.

Connect to `${INSTANCE_ID}` and tunnel (forward, proxy) traffic to the remote IP `192.168.0.10`.

```bash

INSTANCE_ID="i-123456789012345"

aws ssm start-session \
    --target ${INSTANCE_ID} \
    --document-name AWS-StartPortForwardingSessionToRemoteHost \
    --parameters '{ "host":["192.168.0.10"], "portNumber":["443"], "localPortNumber":["8443"] }'

```

---

## documentation

- Documentation at <https://docs.aws.amazon.com/systems-manager/latest/userguide/session-manager-working-with-sessions-start.html>

---

## antonio feijao uk

Happy learning,

[Antonio Feijao](https://www.antoniofeijao.com)
