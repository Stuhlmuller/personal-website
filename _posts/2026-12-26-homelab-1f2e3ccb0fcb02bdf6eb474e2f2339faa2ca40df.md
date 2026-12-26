---
layout: post
title: "Prowlarr now prefers large workers instead of squatting next to its database"
date: 2026-12-26 03:28 -0800
categories: [Homelab]
tags: [homelab, scheduling, node-affinity, renovate, prowlarr]
author: rodman
---

I replaced Prowlarr's pod affinity for its Postgres pod with a weighted node preference, so the single-writer workload lands on a large worker while keeping the hourly Renovate slot free.

## Why I dropped the database co-location term

The old rule used `podAffinity` on the hostname topology to keep Prowlarr near the `media-postgres` pod. That kept database traffic local, but it also meant the scheduler treated the publishing writer as a hard companion of a pod that has no reason to move. Switching to `nodeAffinity` turns that constraint into a scored preference, so a busy node no longer blocks placement outright. The `Recreate` strategy stays, which is the part that actually protects the single writer.

## How the replacement preference reads

The new term is weighted at 100 and matches nodes labelled `homelab.stuhlmuller.dev/batch-memory` with the `6gi-plus` value, while requiring that `homelab.stuhlmuller.dev/renovate-capacity` is absent. Expressing the exclusion as a `DoesNotExist` operator rather than a taint keeps the hourly Renovate slot available to the job that needs it without pinning Prowlarr anywhere in particular. If no large worker is free, the pod still schedules and simply runs with a lower score.

## What the evidence covers and what to check next

This push changes the Helm values plus the claim records and runbook pages that describe them. The updated claims now state the large-worker preference and drop the database-location wording, and the NFS guide reference points at the new line range instead of the old affinity block. Everything here is configuration and documentation, so the next check is a real reconcile: confirm the Prowlarr pod is admitted onto a `6gi-plus` node without the Renovate label and that its database calls still meet the latency it had when both pods shared a host. That pattern of converting a hard co-location rule into a scored preference is worth copying whenever a team finds a batch job's reserved slot being consumed by steady-state workloads.
