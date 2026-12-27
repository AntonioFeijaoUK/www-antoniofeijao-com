---
title: AWS EC2 userdata sample script to build a webpage
description: "AWS EC2 user-data script example that installs Apache and builds a dynamic landing page with instance metadata."
date: 2020-04-21
lastmod: 2026-12-25
topics: [aws]
tags: ["aws", "linux", "bash", "shell", "ec2", "script"]
aliases:
  - "/blog/2020/04/21/aws-sample-ec2-userdata-script-webpage/"
  - "/aws/linux/bash/aws-ec2-userdata-sample-script-to-build-an-webpage/"
---

Sample of an AWS EC2 `userdata` script that installs `apache` and automatically creates an `index.html` file as a landing webpage with information about the instance - `instanceId`, `availabilityZone`, `instanceType` and `region`. This could also be used with [launch configuration](https://docs.aws.amazon.com/autoscaling/ec2/userguide/LaunchConfiguration.html) on an [Auto Scaling Group](https://docs.aws.amazon.com/autoscaling/ec2/userguide/AutoScalingGroup.html) (`ASG`) to run multiple instances behind an [Elastic Load Balancing load balancer](https://docs.aws.amazon.com/autoscaling/ec2/userguide/as-register-lbs-with-asg.html) (`ALB`), to easily show the traffic going to different instances.

> [!NOTE]
> Update, December 2026: use a launch template instead of a launch configuration. New AWS accounts [can no longer create launch configurations](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/environments-cfg-autoscaling-launch-templates.html).

At your own risk, always review what you are running. The command below downloads a script and runs it as `root`.

To run this userdata script, add the code below to the EC2 userdata

```bash
#!/bin/bash
curl https://raw.githubusercontent.com/AntonioFeijaoUK/aws-ec2-userdata-samples/master/sample01-hello-world-region-az.sh | bash
```

Repository is here [https://github.com/AntonioFeijaoUK/aws-ec2-userdata-samples](https://github.com/AntonioFeijaoUK/aws-ec2-userdata-samples)

Direct link is here [https://raw.githubusercontent.com/AntonioFeijaoUK/aws-ec2-userdata-samples/master/sample01-hello-world-region-az.sh](https://raw.githubusercontent.com/AntonioFeijaoUK/aws-ec2-userdata-samples/master/sample01-hello-world-region-az.sh)




Other samples on [AWS](https://aws.amazon.com)

- Sample EC2 with webserver - <https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/user-data.html>

- Sample EC2 metadata - <https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-identity-documents.html>




If you tried it and it helped you understand better how it works, please leave a comment.



---

Happy learning

[Antonio Feijao UK](https://www.antoniofeijao.com/)
