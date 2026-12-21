---
layout: post
title: "Restore Temporary Kubernetes Access for Terragrunt Runners"
date: 2026-12-20 22:40 -0800
categories: [Homelab]
tags: [homelab, ci, kubernetes, tailscale, github-actions]
author: rodman
---

I restored temporary Kubernetes access for Terragrunt CI runners by adding networking and kubeconfig setup steps to both the plan and apply workflows. This lets OpenTofu and Terragrunt reach the cluster through the runner’s Tailscale identity during plan and apply runs.

## Add Tailscale and kubectl Setup Steps

I added steps to both `terragrunt-plan.yml` and `terragrunt-apply.yml` that configure the Tailscale interface resolver, route only the tailnet suffix through MagicDNS, keep the system resolver for public endpoints, select the Tailscale API proxy, create a temporary `homelab-ci` context with `kubectl config`, and switch into that context. The context uses a username-based credentials entry and contains no token.

## Update Documentation and Policy Rules

I updated `ci-cd.md` to describe how both jobs build the runner’s temporary `~/.kube/config` with `kubectl config` before Terragrunt starts, how the proxy identifies the caller from its Tailscale identity, and how the context contains no token. I also adjusted `workflows.rego` to keep the Cilium route preflight rule consistent with the restored access path.

## Verification Status and Next Check

The changes are merged, so the next check is to run a pull request through `terragrunt-plan.yml` and a main push through `terragrunt-apply.yml` to confirm that the runner can reach the Kubernetes API through the Tailscale proxy and that Terragrunt can execute against a live unit.

## Where This Pattern Transfers

A platform team can reuse this approach when CI jobs need short-lived cluster access without long-lived service account tokens. By routing only the tailnet suffix through MagicDNS and building a token-free kubeconfig at runtime, the homelab keeps network exposure narrow while still allowing infrastructure changes to run against live resources.
