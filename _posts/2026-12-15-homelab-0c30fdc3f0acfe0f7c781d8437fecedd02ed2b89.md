---
layout: post
title: "Routing Argo CD repository generation through Harbor with matched init and server images"
date: 2026-12-15 20:02 -0800
categories: [Homelab]
tags: [homelab, argo-cd, harbor, repo-server, gitops]
author: rodman
---

I added a Harbor path for Argo CD repository generation, covering both the initialization and serving images, because the repository server has to start cleanly before Git-backed Applications can be compared. The change keeps recovery practical by preserving the release tag and leaving the bootstrap Helm release independent of repository-server manifest generation.

## Selecting one Harbor mirror for copyutil and repo-server

I used `repoServer.image.repository` to select the same Harbor mirror for the `copyutil` initialization step and the `repo-server` container. I preserved the release tag rather than introducing a separate version, so this change is about image provenance and availability rather than a repository-server upgrade. That choice keeps the initialization and serving sides aligned while I evaluate the new image source.

## Verifying digests, readiness, and a fresh Git comparison

Before the rollout I will confirm a full pull, the same digest in both slots, and a cached copy on every eligible node, and I will check that no Argo operation is running. The merged change does not by itself prove runtime success, so after the rollout the next checks are that the init container completed, the repository server is `Ready`, and both image IDs match. I will then force a hard refresh of an already healthy Git-backed Application and confirm the comparison finishes at the expected revision without errors.

## Recovering through the bootstrap release if repo-server cannot start

If the repository server cannot start, I will stop further GitOps changes, restore Harbor independently, and check the cached images before retrying. The bootstrap Helm release can still be reconciled by the operator without the repository server, so recovery does not depend on the component that failed to generate manifests. If rollback is necessary, I will revert only the reviewed repository override. A platform team moving a generation component to an internal registry can reuse the same pattern: match digests across init and serving containers, prove node cache coverage, verify with a hard refresh of a known healthy Application, and keep an independent bootstrap path for rollback.
