---
layout: post
title: "Stage scoped readers for Harbor Jobservice and Trivy"
date: 2026-12-28 00:59 -0800
categories: [Homelab]
tags: [homelab, harbor, jobservice, trivy, scoped-readers]
author: rodman
---

This push stages scoped read permissions for the Harbor Jobservice and Trivy components, updates the paused state of the Harbor stack, and refreshes the wiki timestamp, preparing the platform for the next reconciliation cycle.

## Stack pause flag set to true

In `IaC/homelab/us-west-2/apps/harbor/stack.hcl` the `paused` flag was changed from `false` to `true`, which tells the reconciler to hold off on provisioning Harbor resources until the newly staged readers have been verified.

## Proxy‑pull metadata added

The file `clusters/homelab/apps/harbor/proxy-pull.yaml` received two new metadata entries named `harbor-proxy-dhi-pull`. These entries surface a pull‑sidecar configuration that the Harbor proxy will use when fetching images.

## Wiki last‑update timestamp refreshed

`openwiki/.last-update.json` was updated with a new `updatedAt` value, moving the recorded time forward so the publishing pipeline reflects the latest content change.
