---
layout: post
title: "Record Cluster Rollout Capacity Prerequisites and Acceptance Checks"
date: 2026-12-14 11:10 -0800
categories: [Homelab]
tags: [homelab, cluster-topology, rollout, capacity]
author: rodman
---

I updated the architecture notes so the cluster rollout record now captures the capacity prerequisites and acceptance checks needed before a rollout can be considered done. The visible evidence shows this is a documentation change in the cluster topology file; one file was withheld from the public patch view, so I am limiting the post to the documented rollout record and the existing GitOps workflow concepts.

## Document Capacity Prerequisites for Cluster Rollout

I added a statement to the cluster topology documentation clarifying that the rollout records the capacity prerequisites and acceptance checks for the cluster rollout. This matters because a rollout is not complete until the required worker capacity is available and the acceptance checks are recorded. I am treating the architecture notes as the place where these prerequisites are captured, since that is where the rollout record already lives in the visible evidence.

## Keep Documentation Aligned with GitOps Evidence

I kept the documentation aligned with the existing GitOps workflow: the rollout record should reflect the actual prerequisites, not assumptions. Checking source declarations does not by itself prove that capacity was available or that the acceptance checks passed, so the updated note is an explicit reminder to record those facts as rollout evidence. I did not change any manifests or scripts in the visible push, so the next runtime confirmation is still a rollout verification.

## Apply the Pattern to Platform Teams

A platform team can use the same technique when it updates its rollout documentation: name the capacity prerequisites and the acceptance checks in one place, and then keep that record synchronized with the actual rollout state. The concrete situation is a team that runs rollout canopies and needs to answer, after a rollout, whether capacity was sufficient and whether the acceptance checks were recorded, without digging through scattered notes.
