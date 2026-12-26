---
title: "AWS CLI command-line script - How to automatically delete the Default-VPCs in all AWS regions"
description: "AWS CLI script walkthrough for deleting default VPCs across regions, with dependency caveats and permission considerations."
date: 2023-09-27
lastmod: 2026-12-25
topics: [aws]
tags: ["aws", "cli", "defaulvpc", "allregions", "linux", "script"]
aliases:
  - "/blog/2023/09/27/aws-delete-all-default-vpcs-in-all-regions/"
  - "/aws/cli/defaulvpc/aws-cli-command-line-script---how-to-automatically-delete-the-default-vpcs-in-all-aws-regions/"
---

AWS CLI command-line script to automatically delete all Default-VPCs in all AWS regions.

The script needs to have enough permissions to run the actions.

The script will fail if there are dependencies other than the ones dealt with in the script.

---

## linux-bash-script

> [!WARNING]
> **USE AT YOUR OWN RISK.** With the delete commands uncommented, this script deletes network resources in every enabled region of the account.
>
> - A deleted default VPC cannot be restored. You can only [create a new one](https://docs.aws.amazon.com/vpc/latest/userguide/work-with-default-vpc.html), with new IDs, using `aws ec2 create-default-vpc`.
> - Without a default VPC, you must specify a subnet when you launch an instance, and anything that relies on the default VPC stops working.
> - Check which account you are in first, with `aws sts get-caller-identity`.
> - Run it as it is first. The delete commands are commented out, so it only lists what it finds. Review that list before you uncomment anything.

> [!NOTE]
> Update, December 2026: the script was corrected. The previous version did not filter on default VPCs, so it could select a non-default VPC, and it had a syntax error while the delete commands were commented out. It now also skips a default VPC that has network interfaces in use.

```bash
#!/bin/bash

## uncomment to see the commands as they are executed.
#set -x

## gets a list of the AWS regions enabled in this account

LIST_OF_REGIONS=$(aws ec2 describe-regions --query "Regions[].RegionName" --output text)

## for-loop to cycle through all regions

for REGION in ${LIST_OF_REGIONS}; do
    echo "---------"
    echo "Region: ${REGION}"

    ## The is-default filter is important: without it, a non-default VPC could be selected and deleted.
    if ! VPCID=$(aws ec2 describe-vpcs --region ${REGION} --filters "Name=is-default,Values=true" --query "Vpcs[].VpcId" --output text);
        then
            echo "ERROR - could not list the VPCs, skipping the region: ${REGION}"
            continue
    fi

    if [ -z "${VPCID}" ];
        then
            echo "NULL - No Default-VPC in the region: ${REGION}"
        else
            echo "Not NULL - There is a Default-VPC in the region: ${REGION}"
            ##
            ## --- use AT YOUR OWN RISK ---
            ##
            ## Uncomment the `aws ec2 ...` lines below to delete the default VPC in all regions.
            ## The script still needs to have enough permission to run the commands.
            ##

            echo "${REGION} : ${VPCID}"

            ## Skip the Default-VPC if it is in use (instances, load balancers, databases, endpoints, ... have network interfaces).
            ## Check this first, because detaching the Internet Gateway cuts off anything that is still running.

            if ! LIST_OF_ENIS=$(aws ec2 describe-network-interfaces --region ${REGION} --filters "Name=vpc-id,Values=${VPCID}" --query "NetworkInterfaces[].NetworkInterfaceId" --output text);
                then
                    echo "ERROR - could not check if the Default-VPC is in use, skipping the region: ${REGION}"
                    continue
            fi

            if [ -n "${LIST_OF_ENIS}" ];
                then
                    echo "IN USE - skipping the Default-VPC: ${VPCID}, network interfaces found: ${LIST_OF_ENIS}"
                    continue
            fi

            ## We need to detach AND delete the correct Internet Gateway (IGW), before we can delete the Default-VPC.

            IGW=$(aws ec2 describe-internet-gateways --region ${REGION} --filters "Name=attachment.vpc-id,Values=${VPCID}" --query 'InternetGateways[].InternetGatewayId' --output text)

            ## IF IGW exists, then detach and delete the IGW from the Default-VPC
            if [ -z "${IGW}" ];
                then
                    echo "NULL - IGW already removed."
                else
                    echo "IGW to detach and delete: ${IGW}, from the Default-VPC: ${VPCID}."
                    #aws ec2 detach-internet-gateway --region ${REGION} --internet-gateway-id ${IGW} --vpc-id ${VPCID}
                    #aws ec2 delete-internet-gateway --region ${REGION} --internet-gateway-id ${IGW}
            fi

            ## From my own experience, also need to delete any subnets associated with the Default-VPC.

            LIST_OF_SUBNETS=$(aws ec2 describe-subnets --region ${REGION} --filters "Name=vpc-id,Values=${VPCID}" --query "Subnets[].SubnetId" --output text)

            for SUBNET in ${LIST_OF_SUBNETS}; do
                echo "Subnet to delete: ${SUBNET}"
                #aws ec2 delete-subnet --region ${REGION} --subnet-id ${SUBNET}
            done

            ## Finally, delete the Default-VPC.

            #aws ec2 delete-vpc --vpc-id ${VPCID} --region ${REGION} && echo "Default-VPC removed successfully." || echo "Something is still not right..."
    fi

done
```

---

## aws-documentation

* <https://docs.aws.amazon.com/cli/latest/reference/ec2/describe-regions.html>
* <https://docs.aws.amazon.com/vpc/latest/userguide/delete-vpc.html>
* <https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/describe-subnets.html>
* <https://repost.aws/knowledge-center/troubleshoot-dependency-error-delete-vpc>

---

Happy learning,

[Antonio Feijao UK](https://www.antoniofeijao.com/)
