---
layout: post
title: "Increase openclaw failure threshold and update cold‑startup guidance"
date: 2026-12-26 03:13 -0800
categories: [Homelab]
tags: [homelab, openclaw, failure-threshold, startup-timeout, application-notes]
author: rodman
---

The recent fix raises the retry budget for openclaw’s startup and records the new cold‑startup window in the homelab runbook.

## Failure threshold adjustment in values.yaml

I raised the `failureThreshold` for the openclaw controller from 360 to 1080, giving the retained‑session repair loop enough time to finish before the pod is considered failed. This change directly addresses the timeout that was cutting off the repair process during early startups.

## Application‑notes markdown refreshed

The `openwiki/workloads/application-notes.md` entry now reflects the observed run: the retained session import grew to 6,435 rows while kubelet was stopping the container, and the documented cold‑startup window was extended to 90 minutes. The note also advises checking import progress and re‑measuring after any migration before shortening the window.

## Verification and next steps

With the higher threshold the openclaw pod should survive the initial repair phase; the next verification step is to watch the pod logs after a restart and confirm the import completes. If the import finishes early, the team can revisit the threshold to bring the startup time back down.
