---
layout: post
title: "Stage Octelium on Second Worker with Gateway Memory Guard"
date: 2026-12-02 00:54 -0800
categories: [Homelab]
tags: [homelab, octelium, worker, daemonset, gateway, descheduler]
author: rodman
---

This push documents the staged expansion of Octelium onto a second worker node while keeping the gateway memory check as a hard gate. The runbook now records the verification steps for zimaboard-1 and notes that the third worker and Descheduler activation remain blocked until capacity evidence exists.

## Second Worker Enrollment Requires Live Gateway Evidence

The runbook entry for zimaboard-1 states that its node-label apply must still pass the gateway memory check. The operator is instructed to verify the DaemonSet has a ready gateway on both labeled nodes and to check where the generated service pods actually run. This makes the memory check an observed runtime condition rather than a static label prerequisite.

## Third Worker and Descheduler Stay Out of Dataplane

The third worker remains outside the dataplane until it can pass the same memory check. The Descheduler Application keeps its CronJob suspended during this stage, and a later activation still requires all three worker labels and live capacity evidence. The runbook now captures this gating explicitly.

## Next Verification

Apply the node label to zimaboard-1, confirm the DaemonSet gateway reports ready on both workers, and validate service pod placement. The third worker and Descheduler activation remain deferred until the same memory check passes on the third node.
