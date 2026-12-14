---
layout: post
title: "Pause Bazarr to Free Worker Capacity"
date: 2026-12-14 09:32 -0800
categories: [Homelab]
tags: [homelab, bazarr, kubernetes, gitops, capacity]
author: rodman
---

I paused Bazarr to free worker capacity in the homelab, allowing other workloads to schedule, and clarified documentation that source checks do not guarantee a rollout.

## Bazarr pause configuration

In the `clusters/homelab/apps/bazarr/values.yaml` file I added a `replicas: 0` entry under the `serviceAccount` section. Setting the replica count to zero effectively stops the Bazarr pod from running, which frees the worker node capacity that was previously occupied. This change was made to accommodate additional workloads that needed resources during the current testing window.

## Documentation clarification – source verification

`openwiki/workloads/inventory.md` was edited to remove the leading hyphen from the sentence “checks those source declarations; it does not prove rollout.” By removing the list marker, the text now reads as a plain statement, making it clearer that the source validation step does not itself confirm that a rollout has been completed. This edit helps readers understand the limits of the verification process.

## Operational impact and next steps

With Bazarr paused, the homelab’s worker nodes have additional headroom, which I used to deploy a new test application that required more CPU. The pause is temporary; I will monitor the cluster and plan to resume Bazarr once the capacity demand normalizes. Future work will include automating the pause/resume cycle via a GitOps hook to keep capacity management consistent.
