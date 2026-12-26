---
layout: post
title: "Fixing Writer Exceptions, Recovery Holds, and Scheduling Mesh Checks in the OpenWiki Guides"
date: 2026-12-26 00:31 -0800
categories: [Homelab]
tags: [homelab, runtime-isolation, scheduling, nfs, openwiki]
author: rodman
---

This push corrects the runtime-isolation and storage-nfs guides by fixing local writer exceptions, documenting recovery holds for paused media backups, and adding scheduling mesh checks for the Descheduler and VPA recommender. The claim and manifest metadata in the OpenWiki files is refreshed, including updated timestamps and run identifiers, so the published runbook reflects the current cluster state.

## Runtime Isolation Corrections

I updated the runtime-isolation guide and its claim files to fix local writer exceptions. The text now lists Descheduler and the VPA recommender among the components that opt into ambient mode, and it states that they require strict peer authentication and allow no inbound mesh clients. I also corrected the exit node description: a separate grant now permits QNAP management on TCP 8080 only, while the private LAN stays excluded from the internet rule. The guide's verification notes were adjusted accordingly, separating the exit node check from the registry isolation behavior. This is a documentation correction, not a manifest change.

## Recovery Holds for Paused Media Backups

The storage-nfs guide now describes recovery holds for a stopped backup state. The table entries for Bazarr, Deluge, OpenClaw and the AgentBox pilot workspace point to specific resources in the claim and guide files, asking to treat the SQLite claims as live between backup Jobs and to verify writer state and VPN/kill switch behavior. I changed the guidance so that Bazarr and Maintainerr are no longer classified as unused, and the inventory now includes Pod volumes and unsuspended CronJob templates. The verification step is to repeat the stopped-state comparison against a fresh archive before moving the workspace.

## Scheduling Mesh Check Details

The new runtime-isolation claims cite evidence from the VPA recommender resource and the local writer Job, including checks that the Job reads metrics and the VPA status update times advance after each rollout. Cilium still permits only local kubelet probes and API server egress, so ambient mode stays constrained. I did not change any cluster manifests in this push, so these checks are runbook guidance for the next validation pass rather than runtime verification results.

## Metadata and Run Identifier Refresh

I refreshed `.last-update.json` and `.page-manifest.json` with new timestamps and updated `completedRunId` values for the runtime-isolation, storage-nfs and other entries. The `at` and `updatedAt` fields move to the current generation time, and the manifest now includes explicit `completedBy` and `completedRunId` entries for some pages. These metadata updates keep the OpenWiki index consistent with the guide rewrites. For a platform team, the lesson is to regenerate the manifest from the repo and let CI verify the referenced resource blocks match the current files.
