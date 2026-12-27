---
title: AWS Certified Security Specialty exam guide and study notes
description: "Study notes for the AWS Certified Security - Specialty exam (SCS-C03): the six domains, what each task covers, and key facts to remember."
lastmod: 2026-12-27
tags: ["aws", "security", "specialty", "exam", "study", "page"]
ai_assisted: true
---

Study notes for the AWS Certified Security - Specialty exam, version **SCS-C03**, which replaced SCS-C02 on 2 December 2025.

> [!NOTE]
> Rewritten in December 2026 from the official exam guide and AWS documentation, with AI help. The first version of this page covered SCS-C01, for Antonio Feijao's re-certification in 2022. The objectives below are summaries, so use the [official SCS-C03 exam guide](https://docs.aws.amazon.com/aws-certification/latest/security-specialty-03/security-specialty-03.html) as the reference.

## The exam at a glance

* **Questions:** 65. Of these, 50 count towards the score and 15 are unscored and not marked as such.
* **Question types:** multiple choice, multiple response, ordering and matching.
* **Pass mark:** 750, on a scale of 100 to 1,000. You need to pass the exam overall, not each domain.
* **Guessing:** there is no penalty, so answer every question.
* **Experience:** aimed at people with the equivalent of 3 to 5 years securing cloud solutions.
* **Time, price and languages:** check the [certification page](https://aws.amazon.com/certification/certified-security-specialty/) before you book, because these change.

### Domains and weights

| Domain | SCS-C03 weight |
|---|---|
| 1. Detection | 16% |
| 2. Incident Response | 14% |
| 3. Infrastructure Security | 18% |
| 4. Identity and Access Management | 20% |
| 5. Data Protection | 18% |
| 6. Security Foundations and Governance | 14% |

### What changed from SCS-C02

* Detection and Incident Response are now separate domains, and logging is part of Detection.
* Identity and Access Management grew from 16% to 20%. Infrastructure Security went from 20% to 18%.
* New content includes guardrails for generative AI applications, the Open Cybersecurity Schema Framework (OCSF), encryption between nodes, imported key material, and masking of sensitive data.

The full list is in AWS's [comparison of SCS-C02 and SCS-C03](https://docs.aws.amazon.com/aws-certification/latest/security-specialty-03/security-specialty-03-appendix-b.html).

### What you should already know

* The shared responsibility model
* Identity at scale and multi-account governance
* Logging, monitoring and vulnerability management
* Incident response and root cause analysis
* Firewall rules for layers 3 to 7
* Encryption at rest and in transit
* Backups and disaster recovery
* Software supply chain risks and responding to an audit

Designing cryptographic algorithms, analysing traffic at packet level and training machine learning models are out of scope.

---

## Domain 1 - Detection (16%)

**1.1 Monitoring and alerting**

* Work out what a workload needs to monitor, including health checks.
* Bring security events together, then build metrics, alerts and dashboards with GuardDuty, Security Lake, Security Hub and Macie.
* Automate regular assessments with AWS Config conformance packs, Security Hub and Systems Manager State Manager.

**1.2 Logging**

* Choose log sources from the network design and the threats: VPC Flow Logs, transit gateway flow logs, Route 53 Resolver logs.
* Configure an organisation-wide CloudTrail trail, a dedicated CloudWatch logging account and the CloudWatch agent.
* Store logs in a data lake, and analyse them with CloudWatch Logs Insights, Athena, OpenSearch Service and Managed Grafana.

**1.3 Troubleshooting**

* Find out why logs or alerts are missing: function, permissions, then configuration. Expect Lambda, API Gateway, CloudFront and the CloudWatch agent.

**Remember**

* CloudTrail does [not log data events by default](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/logging-data-events-with-cloudtrail.html), such as S3 object reads or Lambda invocations.
* CloudTrail [log file validation](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-log-file-validation-intro.html) shows whether a log file was changed or deleted after delivery.
* GuardDuty reads CloudTrail management events, VPC Flow Logs and DNS query logs [through its own stream](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_data-sources.html). You do not need to turn on flow logs for it. If instances use another DNS resolver, GuardDuty cannot see those queries.
* [VPC Flow Logs leave out](https://docs.aws.amazon.com/vpc/latest/userguide/flow-logs-limitations.html) some traffic, such as queries to the Amazon DNS server, instance metadata (`169.254.169.254`) and DHCP. They never contain the packet payload.
* [Security Lake](https://docs.aws.amazon.com/security-lake/latest/userguide/what-is-security-lake.html) normalises data to OCSF and stores it as Parquet.
* [Security Hub CSPM and Security Hub](https://docs.aws.amazon.com/securityhub/latest/userguide/what-are-securityhub-services.html) are now two services. CSPM checks your posture against standards. Security Hub correlates and prioritises findings from CSPM, GuardDuty, Inspector and others.

---

## Domain 2 - Incident Response (14%)

**2.1 Plan and test**

* Write response plans and runbooks, for example with Systems Manager OpsCenter.
* Prepare in advance: responder access, security tools, a small blast radius and Shield Advanced.
* Test the plan with Fault Injection Service and Resilience Hub.
* Automate the response with Systems Manager, Step Functions, Lambda, Application Recovery Controller and Automated Forensics Orchestrator for Amazon EC2.

**2.2 Respond**

* Capture and protect logs as forensic evidence, then search and correlate them.
* Validate a finding before acting, to understand its scope and impact.
* Contain, eradicate and recover, for example with network isolation and clean backups.
* Find the root cause, for example with Amazon Detective.

**Remember**

* **Compromised EC2 instance:** collect evidence before you terminate it. Capture memory first, because it is lost when the instance stops, then snapshot the EBS volumes.
* Changing a security group [does not immediately cut tracked connections](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/security-group-connection-tracking.html). Use a network ACL when existing traffic must stop at once.
* **Compromised role:** [revoke its active sessions](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_revoke-sessions.html). This denies credentials issued before that moment, but not new sessions, so fix the cause too.
* **Exposed access key:** deactivate it, check CloudTrail for what it did, and look for new users, roles or keys that it created.
* [Detective](https://docs.aws.amazon.com/detective/latest/userguide/what-is-detective.html) keeps up to a year of history for investigations. GuardDuty detects; Detective explains.

---

## Domain 3 - Infrastructure Security (18%)

**3.1 Network edge**

* Choose edge protection for the expected threats: CloudFront, AWS WAF, Shield Advanced, CORS on S3 and IoT policies.
* Write WAF rules for the OWASP Top 10, geography, rate limits and client fingerprints.
* Integrate third-party WAF rules and OCSF data.

**3.2 Compute**

* Build hardened AMIs and container images with EC2 Image Builder and Systems Manager.
* Give workloads permissions through instance profiles, service roles and execution roles.
* Scan with Inspector, watch runtimes with GuardDuty, and patch with Patch Manager.
* Give administrators access with Session Manager or EC2 Instance Connect.
* Find vulnerabilities in the pipeline, and protect generative AI applications against the OWASP Top 10 for LLM Applications.

**3.3 Network**

* Use security groups, network ACLs and Network Firewall, and segment north-south and east-west traffic.
* Secure hybrid and multi-cloud links with Site-to-Site VPN, Direct Connect and MACsec.
* Find unnecessary access with Network Access Analyzer and Inspector reachability findings.

**Remember**

* Security groups are stateful and only allow. Network ACLs are stateless and can deny, so they need rules for return traffic.
* For CloudFront, create the [WAF web ACL](https://docs.aws.amazon.com/waf/latest/developerguide/how-aws-waf-works-resources.html) and the [ACM certificate](https://docs.aws.amazon.com/acm/latest/userguide/acm-services.html) in US East (N. Virginia).
* Use [origin access control (OAC)](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-restricting-access-to-s3.html) to keep an S3 origin private. It replaces origin access identity and supports SSE-KMS.
* Direct Connect [does not encrypt traffic by default](https://docs.aws.amazon.com/directconnect/latest/UserGuide/encryption-in-transit.html). Use a VPN over it, or [MACsec](https://docs.aws.amazon.com/directconnect/latest/UserGuide/MACsec.html) where the connection supports it.
* [Session Manager](https://docs.aws.amazon.com/systems-manager/latest/userguide/session-manager.html) needs no open inbound ports, bastion hosts or SSH keys.
* Require [IMDSv2](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configuring-instance-metadata-service.html), which uses session tokens, to reduce credential theft through server-side request forgery.
* [Bedrock Guardrails](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails.html) filter harmful content, prompt attacks, denied topics and sensitive information. They do not replace least privilege for the application.

---

## Domain 4 - Identity and Access Management (20%)

**4.1 Authentication**

* Choose the right identity service: IAM Identity Center for the workforce, Cognito for application users, and roles for workloads.
* Use MFA, identity providers and temporary credentials from STS, including S3 presigned URLs.
* Troubleshoot sign-in with CloudTrail, Cognito, permission sets and Directory Service.

**4.2 Authorisation**

* Design access with resource policies, role trust policies, IAM Roles Anywhere and Verified Permissions.
* Compare role-based (RBAC) and attribute-based (ABAC) access control, including tags.
* Apply least privilege with permissions boundaries and session policies.
* Investigate failures and unintended access with the IAM Policy Simulator and IAM Access Analyzer.

**Remember**

* Everything is denied by default, and an [explicit deny always wins](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic_policy-eval-denyallow.html).
* A [permissions boundary](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.html) sets the maximum that identity-based policies can grant. It grants nothing by itself.
* [Cross-account access](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic-cross-account.html) needs permission on both sides: the resource policy and the caller's identity policy.
* Use an [external ID](https://docs.aws.amazon.com/IAM/latest/UserGuide/confused-deputy.html) when a third party assumes a role in your account, to prevent the confused deputy problem.
* A [presigned URL](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-presigned-url.html) has the permissions of whoever created it, and works many times until it expires.

---

## Domain 5 - Data Protection (18%)

**5.1 Data in transit**

* Require TLS, for example with load balancer security policies.
* Keep access private with PrivateLink, VPC endpoints, Client VPN and Verified Access.
* Encrypt traffic between nodes in EMR, EKS and SageMaker AI, and know what Nitro instances encrypt.

**5.2 Data at rest**

* Choose between KMS and CloudHSM, and between client-side and server-side encryption.
* Protect integrity with S3 Object Lock, Glacier Vault Lock, versioning and code signing.
* Manage retention with lifecycle policies, and protect backups from ransomware with AWS Backup.

**5.3 Secrets, keys and confidential data**

* Rotate credentials with Secrets Manager.
* Manage imported key material, external key stores and multi-Region keys.
* Mask sensitive data in CloudWatch Logs and SNS.
* Issue private certificates with AWS Private CA.

**Remember**

* An IAM policy alone is not enough for a KMS key: the [key policy must allow it](https://docs.aws.amazon.com/kms/latest/developerguide/key-policies.html).
* [Automatic rotation](https://docs.aws.amazon.com/kms/latest/developerguide/rotate-keys.html) works only for symmetric keys with key material that KMS generated. Symmetric keys with imported material support on-demand rotation. Asymmetric and HMAC keys need manual rotation.
* With [imported key material](https://docs.aws.amazon.com/kms/latest/developerguide/importing-keys.html), you keep the original copy, can set an expiry date, and can [delete it at once](https://docs.aws.amazon.com/kms/latest/developerguide/importing-keys-delete-key-material.html). Deleting a KMS key takes a [waiting period of 7 to 30 days](https://docs.aws.amazon.com/kms/latest/developerguide/deleting-keys.html).
* [Multi-Region keys](https://docs.aws.amazon.com/kms/latest/developerguide/multi-region-keys-overview.html) share the same key ID and key material, so one Region can decrypt what another encrypted.
* [S3 Object Lock](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html) needs versioning. In compliance mode nobody can shorten the retention, not even the root user. In governance mode, users with a special permission can. A legal hold has no end date.
* S3 has [encrypted new objects by default](https://docs.aws.amazon.com/AmazonS3/latest/userguide/default-encryption-faq.html) with SSE-S3 since January 2023. To refuse plain HTTP, deny requests where [`aws:SecureTransport`](https://docs.aws.amazon.com/AmazonS3/latest/userguide/example-bucket-policies.html) is `false`.
* [CloudWatch Logs masking](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/mask-sensitive-log-data.html) applies when data is ingested, so older events stay unmasked. Reading the original needs `logs:Unmask`.
* Choose Secrets Manager over [Parameter Store](https://docs.aws.amazon.com/systems-manager/latest/userguide/systems-manager-parameter-store.html) when you need automatic rotation.

---

## Domain 6 - Security Foundations and Governance (14%)

**6.1 Accounts**

* Set up AWS Organizations and Control Tower, in new and existing environments.
* Use organisation policies: service control policies (SCPs), resource control policies (RCPs), declarative policies and AI service opt-out policies.
* Give security services a delegated administrator account.
* Protect root users: central root access, MFA and a break-glass procedure.

**6.2 Deployment**

* Deploy infrastructure as code safely with CloudFormation StackSets, CloudFormation Guard and `cfn-lint`.
* Organise resources with tags, and enforce rules centrally with Firewall Manager.
* Share resources with Service Catalog and AWS RAM.

**6.3 Compliance**

* Detect and fix non-compliant resources with AWS Config and Security Hub.
* Collect evidence with Audit Manager and Artifact.
* Review designs with the Well-Architected Tool.

**Remember**

* [SCPs](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps.html) limit principals and [RCPs](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_rcps.html) limit resources. Neither grants permissions, and neither affects the management account or service-linked roles. Keep workloads out of the management account.
* [Control Tower controls](https://docs.aws.amazon.com/controltower/latest/controlreference/control-behavior.html) are preventive, detective or proactive. Proactive controls check resources before they are created.
* You can [remove root credentials from member accounts](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_root-enable-root-access.html) and manage root access centrally.
* [Artifact](https://docs.aws.amazon.com/artifact/latest/ug/what-is-aws-artifact.html) gives you AWS's own compliance reports. Audit Manager collects evidence about your use of AWS.

---

## On the exam, but closed or changing

These names are in the exam guide, but AWS has since closed or changed them. Learn them for the exam, and check before you design with them. Status checked in December 2026.

* **Amazon CodeGuru Security:** [support ended on 20 November 2025](https://docs.aws.amazon.com/cli/latest/reference/codeguru-security/).
* **SNS message data protection:** [closed to new customers since 30 April 2026](https://docs.aws.amazon.com/sns/latest/dg/sns-message-data-protection-availability-change.html).
* **CloudTrail Lake:** [closed to new customers since 31 May 2026](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-lake-service-availability-change.html). CloudTrail itself is not affected.
* **AWS Audit Manager:** [closed to new customers](https://docs.aws.amazon.com/audit-manager/latest/userguide/audit-manager-availability-change.html).
* **Amazon Q Business:** [closed to new customers](https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/what-is.html).
* **Amazon Q Developer:** its [IDE plugins lose support on 30 April 2027](https://docs.aws.amazon.com/amazonq/latest/qdeveloper-ug/what-is.html).

---

## In-scope AWS services

The [official list](https://docs.aws.amazon.com/aws-certification/latest/security-specialty-03/scs-02-in-scope-services.html) is not complete: the security side of any service can appear.

### Security, Identity, and Compliance

* AWS Artifact
* [AWS Audit Manager](https://aws.amazon.com/audit-manager/) - [FAQs](https://aws.amazon.com/audit-manager/faqs/)
* [AWS Certificate Manager (ACM)](https://aws.amazon.com/certificate-manager/) - [FAQs](https://aws.amazon.com/certificate-manager/faqs/)
* [AWS CloudHSM](https://aws.amazon.com/cloudhsm/) - [FAQs](https://aws.amazon.com/cloudhsm/faqs/)
* Amazon Cognito
* [Amazon Detective](https://aws.amazon.com/detective/) - [FAQs](https://aws.amazon.com/detective/faqs/)
* [AWS Directory Service](https://aws.amazon.com/directoryservice/) - [FAQs](https://aws.amazon.com/directoryservice/faqs/)
* [AWS Firewall Manager](https://aws.amazon.com/firewall-manager/) - [FAQs](https://aws.amazon.com/firewall-manager/faqs/)
* Automated Forensics Orchestrator for Amazon EC2
* [Amazon GuardDuty](https://aws.amazon.com/guardduty/) - [FAQs](https://aws.amazon.com/guardduty/faqs/)
* [AWS IAM Identity Center](https://aws.amazon.com/iam/identity-center/) - [FAQs](https://aws.amazon.com/iam/identity-center/faqs/)
* [AWS Identity and Access Management (IAM)](https://aws.amazon.com/iam/) - [FAQs](https://aws.amazon.com/iam/faqs/)
* [Amazon Inspector](https://aws.amazon.com/inspector/) - [FAQs](https://aws.amazon.com/inspector/faqs/)
* [AWS Key Management Service (AWS KMS)](https://aws.amazon.com/kms/) - [FAQs](https://aws.amazon.com/kms/faqs/)
* [Amazon Macie](https://aws.amazon.com/macie/) - [FAQs](https://aws.amazon.com/macie/faq/)
* [AWS Network Firewall](https://aws.amazon.com/network-firewall/) - [FAQs](https://aws.amazon.com/network-firewall/faqs/)
* AWS Private Certificate Authority
* AWS Secrets Manager
* [AWS Security Hub](https://aws.amazon.com/security-hub/) - [FAQs](https://aws.amazon.com/security-hub/faqs/)
* Amazon Security Lake
* AWS Security Token Service (AWS STS)
* [AWS Shield](https://aws.amazon.com/shield/) - [FAQs](https://aws.amazon.com/shield/faqs/)
* [AWS WAF](https://aws.amazon.com/waf/) - [FAQs](https://aws.amazon.com/waf/faqs/)

### Management and Governance

* AWS CloudFormation
* [AWS CloudTrail](https://aws.amazon.com/cloudtrail/) - [FAQs](https://aws.amazon.com/cloudtrail/faqs/)
* [Amazon CloudWatch](https://aws.amazon.com/cloudwatch/) - [FAQs](https://aws.amazon.com/cloudwatch/faqs/)
* [AWS Config](https://aws.amazon.com/config/) - [FAQs](https://aws.amazon.com/config/faq/)
* AWS Control Tower
* Amazon Managed Grafana
* [AWS Organizations](https://aws.amazon.com/organizations/) - [FAQs](https://aws.amazon.com/organizations/faqs/)
* AWS Resilience Hub
* AWS Resource Access Manager (AWS RAM)
* AWS Service Catalog
* [AWS Systems Manager](https://aws.amazon.com/systems-manager/) - [FAQs](https://aws.amazon.com/systems-manager/faq/)
* [AWS Trusted Advisor](https://aws.amazon.com/premiumsupport/technology/trusted-advisor/) - [FAQs](https://aws.amazon.com/premiumsupport/faqs/#AWS_Trusted_Advisor)
* AWS User Notifications
* AWS Well-Architected Tool

### Networking and Content Delivery

* [Amazon VPC](https://aws.amazon.com/vpc/) - [FAQs](https://aws.amazon.com/vpc/faqs/), including security groups, network ACLs, endpoints, Network Access Analyzer and [flow logs](https://docs.aws.amazon.com/vpc/latest/userguide/flow-logs.html)
* Amazon Application Recovery Controller
* AWS Client VPN
* [Amazon CloudFront](https://aws.amazon.com/cloudfront/)
* AWS Direct Connect
* [Elastic Load Balancing](https://aws.amazon.com/elasticloadbalancing/)
* [Amazon Route 53](https://aws.amazon.com/route53/)
* AWS Site-to-Site VPN
* AWS Transit Gateway
* AWS Verified Access
* Amazon Verified Permissions

### Compute, storage and other services

* [Amazon API Gateway](https://aws.amazon.com/api-gateway/)
* Amazon Athena
* AWS Backup
* Amazon Bedrock
* Amazon Data Lifecycle Manager
* AWS DataSync
* Amazon EC2, including EC2 Image Builder and EC2 Instance Connect
* Amazon EFS
* Amazon EKS
* Amazon EMR
* AWS Fault Injection Service
* Amazon FSx for Lustre
* AWS IoT Core
* AWS Lambda
* Amazon OpenSearch Service
* Amazon Q Business and Amazon Q Developer
* [Amazon S3](https://aws.amazon.com/s3/) - [FAQs](https://aws.amazon.com/s3/faqs/)
* Amazon SageMaker AI
* Amazon SNS
* AWS Step Functions
