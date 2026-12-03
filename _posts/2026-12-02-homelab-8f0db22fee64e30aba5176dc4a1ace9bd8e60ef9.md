---
layout: post
title: "Recording Protected Cilium Subnet Peer Checks in CI Pipeline"
date: 2026-12-02 19:40 -0800
categories: [Homelab]
tags: [homelab, ci, cilium, network, gitops]
author: rodman
---

This push adds protected Cilium subnet peer verification to the CI pipeline, ensuring that route inventory and identity checks are recorded before maintenance runs.

## Cilium Peer Check Integration

The .github/workflows/platform-maintenance.yml change records the protected Cilium subnet peer checks, integrating the new verification step into the maintenance job so that peer status is captured before any Talos route operations proceed.

## Validation Gates Update

openwiki/operations/validation-gates.md now documents the rejected peer selection records counts and fixed identity and route checks, giving operators visibility into diagnostic outcomes for the Cilium subnet.

## Offline and CI Script Adjustments

scripts/ci/offline-checks.sh receives a one‑line fix, and scripts/ci/platform-maintenance-stage.sh adds snapshot status capture and enhanced runner‑state diagnostics for the Talos route inventory, including checks for runner readiness, tag matches, and IPv4 address counts.

## Verification and Next Steps

I will run the updated offline‑checks script and monitor the maintenance job to confirm that the new Cilium peer checks pass without regressions. The next check is to observe the CI run and ensure the recorded peer statuses reflect the expected state.
