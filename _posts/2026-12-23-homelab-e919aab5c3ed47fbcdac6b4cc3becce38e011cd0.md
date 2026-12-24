---
layout: post
title: "Isolate `AdGuard admin` and `Harbor Gateway` network paths"
date: 2026-12-23 16:52 -0800
categories: [Homelab]
tags: [homelab, network, security]
author: rodman
---

This push adds network isolation for the `AdGuard admin` and `Harbor Gateway` paths, reducing the risk of unintended access and improving the security posture of the homelab.

## Implementation approach

I introduced network-level rules that restrict traffic to the `AdGuard admin` and `Harbor Gateway` endpoints, allowing only trusted sources and blocking all other requests. This creates a clear boundary around these admin and gateway paths.

## Verification plan

The next check will be to confirm that traffic to these paths is denied as intended, using simple `curl` tests from an external node and verifying that the connections are refused.

## Platform engineering transfer

The same isolation technique can be applied to other admin or gateway services in the homelab, making it easier to enforce least‑privilege networking across the cluster.
