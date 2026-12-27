---
title: "AWS IAM Policy Simulator"
description: "Practical guide to AWS IAM Policy Simulator for validating least-privilege access, testing policy changes safely, and troubleshooting denied permissions before production rollout."
date: 2024-11-14
lastmod: 2026-12-25
topics: [aws]
tags: ["aws", "iam", "policy", "simulator"]
aliases:
  - "/blog/2024/11/14/aws-iam-policy-simulator/"
  - "/aws/iam/policy/aws-iam-policy-simulator/"
---

How to validate AWS IAM policies with the IAM Policy Simulator.

## Introduction

The IAM Policy Simulator is an underutilised yet powerful tool that helps verify the impact of IAM policies before deployment.

Policy validation helps to enforce the principle of least privilege, especially in environments with strict compliance requirements.
<!--more-->

> [!NOTE]
> Update, December 2026: the simulator [moved to the IAM console in July 2026](https://aws.amazon.com/about-aws/whats-new/2026/07/iam-policy-simulator-iam-console/). AWS no longer maintains the standalone site at `policysim.aws.amazon.com`, so open it from the navigation pane of the IAM console instead.

---

## Key Use Cases

**Testing policy changes**

Validate updated policies for roles or users without affecting the actual environment.

**Access validation**

Confirm which resources a user or role can access, especially when integrating with services that have complex permission structures.

**Debugging permission denied issues**

Useful for troubleshooting access issues quickly, reducing the time to resolution.

---

## Practical Walkthrough

**Accessing the Policy Simulator**

Open the [IAM console](https://console.aws.amazon.com/iam/) and choose the policy simulator in the navigation pane.

You need permission to run simulations (`iam:SimulatePrincipalPolicy`), and the console also needs permission to list identities and read their policies. See [the permissions required to use the policy simulator](https://docs.aws.amazon.com/IAM/latest/UserGuide/permissions-required_policy-simulator.html).

## Setting Up a Simulation

**Select the IAM role**

Choose the role you want to test, for example `my-user-sso-role`.

**Simulate permissions**

Add the actions you want to test (e.g., `s3:ListBucket`, `ec2:StartInstances`).

**Select resources**

If needed, specify resource ARNs to check resource-level permissions.

**Interpreting results**

Each action comes back as allowed or denied. A denial is either explicit (a `Deny` statement matched) or implicit (nothing allowed the action).

The results can point to misconfigured policies, such as over-permissive access or unnecessary denials.

The simulator evaluates policies; it does not make the real request. Results can differ from your live environment, so still test the actual access.

If the account is in AWS Organizations, the simulator also [evaluates service control policies (SCPs)](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_testing-policies.html), but it does not support resource control policies (RCPs). An action that shows as allowed can still be blocked by an RCP.

---

## Common Scenarios

Validating access for federated SSO users.

Testing policies during infrastructure deployments (e.g., ensuring least privilege access for CI/CD pipelines).

## Tips for Best Practices

**Version control policies**

Keep policies in version control, and always test changes in the simulator before applying them to live environments.

**Use tags and conditions**

Optimise policies by testing with tag-based conditions for fine-grained access.

**Incorporate into automation**

Use the AWS CLI (`aws iam simulate-principal-policy` and `aws iam simulate-custom-policy`) to automate policy checks in your CI/CD pipelines.

## Conclusion

The IAM Policy Simulator helps to prevent misconfigurations and potential security breaches.

Consider making it part of your routine access management workflow.

---

Happy learning,

[Antonio Feijao UK](https://www.antoniofeijao.com/)
