---
layout: post
title: "Move Fleet, Langfuse and OpenClaw Pulls Onto Harbor Proxy Readers"
date: 2026-12-20 03:51 -0800
categories: [Homelab]
tags: [homelab, harbor, fleet, langfuse, openclaw, gitops]
author: rodman
---

This push finishes a migration I have been working toward: Fleet, Langfuse and OpenClaw no longer pull their workload images directly from upstream registries. Every affected manifest and Helm values file now carries explicit Harbor proxy pull secrets, the Langfuse Postgres CI guard was updated to expect the new proxy repository path, and the OpenClaw batch check was simplified to a single upstream reference. It is one commit that turns an egress path I already run into the only egress path these apps know.

## Attach proxy pull secrets across the Fleet manifests

The Fleet deployment, MySQL stateful workload, Redis workload and backup job each gained an `imagePullSecrets` block naming the `harbor-proxy-dockerhub-pull` reader. That means the whole Fleet stack, including its data services and the recurring backup job, now authenticates to Harbor and resolves Docker Hub images through the proxy project rather than reaching upstream directly. The migration is merged configuration, not a runtime result; the proof will be the next rollout where every Fleet pod pulls through Harbor without an upstream pull.

## Split Langfuse and OpenClaw readers by registry

Langfuse keeps a separation I like: the data-plane services use the Docker Hub proxy reader, while the Langfuse web image still resolves through the dedicated docker.langfuse.com copy, so the Helm values only add pull secrets where the underlying registry actually changed. OpenClaw takes both the Docker Hub and GHCR proxy readers because its declared workloads, including paused templates, span two upstream registries. The guide update is explicit that paused clients stay inactive while their templates are updated, which keeps the change safe to sync.

## Update the CI guards to match the new paths

Two CI scripts changed with the manifests. The Langfuse Postgres checkpoint assertion now requires a pinned digest under the Harbor Docker Hub proxy path instead of the old mirror path, so a Langfuse release that slips back to the previous repository fails the check. The OpenClaw batch native check now reconstructs a single `ghcr.io/openclaw/openclaw` reference instead of branching on repository names. These are merged test changes, not test outcomes, so my next check is a full CI run on this commit to confirm both guards pass against the migrated values. The commit subject also names a Bazel cache pull migration, but that diff sits in the withheld files, so I am reading its scope from the subject rather than the excerpts.

## Handle the Fleet backup hook carefully during sync

The guide adds an operational note worth keeping in writing: Fleet's initial backup is a PostSync hook with before-hook-creation deletion, so the safe move is to selectively sync the recurring CronJob and leave the completed hook untouched. Its new template with the pull secret applies at the next normal hook creation. This is the kind of GitOps footgun a platform team should document the same way, because a blunt full sync against a hook that owns completed work can destroy evidence even when the manifest change itself is harmless.
