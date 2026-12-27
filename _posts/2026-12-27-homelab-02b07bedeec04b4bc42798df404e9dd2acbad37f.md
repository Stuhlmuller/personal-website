---
layout: post
title: "Retaining Harbor's PostgreSQL Claim Against Argo CD Pruning"
date: 2026-12-27 05:49 -0800
categories: [Homelab]
tags: [homelab, harbor, argocd, postgresql, gitops, persistence]
author: rodman
---

Before adding a scoped image reader path to Harbor, I had to make sure the database behind it would survive routine GitOps reconciles. This push adds a dedicated PersistentVolumeClaim for Harbor's PostgreSQL instance and marks it to be kept rather than pruned.

## A Claim That Outlives the Application Lifecycle

The new claim is a standalone object in the Harbor namespace, separate from the application manifests that reference it, so its lifecycle does not ride along with whatever release or chart owns the pods. It requests a fixed amount of block storage, is bound to the retention-oriented NFS storage class I use for data I do not want a controller to discard, and is restricted to single-node read-write access, which matches a single PostgreSQL instance. Declaring it as its own object is deliberate: if I later remove or rework the database workload, the volume of data is not an automatic casualty of that cleanup.

## Sync-Wave Ordering and Prune Protection

Two Argo CD annotations carry the intent. The sync wave places the claim early enough that it is present before the pods that mount it are scheduled, which removes the ordering gap I would otherwise get from manifests applied together. The sync options pair `Prune=false` with `Delete=false`, so the claim is not deleted when the application is pruned and the underlying object is left behind when the claim itself is removed. Worth being clear about what this change is: it is configuration only. I have no runtime evidence yet that a fresh sync binds the claim early or that a prune cycle leaves it intact.

## Verification Still To Run

The next checks are a dry sync to confirm the claim lands ahead of the workloads that mount it, an inspect of the resulting bound state, and a deliberate prune test to watch the claim survive. I also want to see PostgreSQL come back up on existing data rather than an empty directory, since that is the failure mode the retention options exist to prevent. The commit subject also mentions a scoped image reader; only this claim is visible in the excerpts I reviewed, so I am not treating the reader side as verified.

## Where This Pattern Transfers

Any team running stateful services through Argo CD eventually meets the same fork: a claim referenced by an application object inherits that application's deletion behaviour, and one declared on its own is only as durable as its sync options. The reusable technique is to separate the storage lifecycle from the workload lifecycle up front, then encode the protection explicitly in annotations so it is reviewable in a diff rather than remembered as tribal knowledge. A platform team onboarding a new database-backed service can reuse the same shape before the first prune burns it.
