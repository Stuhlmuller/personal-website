---
layout: post
title: "Webhook replicas spread across distinct nodes with Harbor digest verification"
date: 2026-12-14 21:58 -0800
categories: [Homelab]
tags: [homelab, cert-manager, webhook, node-placement, harbor, rollback]
author: rodman
---

This push adds explicit placement and resource‑reservation rules for the two cert‑manager admission webhook replicas and ties the rollout to a full pull of the same Harbor digest on each destination. The changes live in `docs/rollback-argocd-apps.md` and `openwiki/architecture/cluster-topology.md`; they guide a controlled move from a singleton to a paired deployment while preserving admission continuity.

## Webhook placement rules and per‑pod resource reservations

The new `### Webhook placement` block in `docs/rollback-argocd-apps.md` states that the two webhook replicas must run on distinct hosts labeled `homelab.stuhlmuller.dev/batch-memory=6gi-plus`. A third eligible host is allowed for surge. Each pod reserves 25m CPU and 48Mi memory alongside scheduled Jobs, Cilium and eviction headroom. Before moving a webhook I need to verify a full pull of the same digest from Harbor on each destination node, and I must watch EndpointSlices and run certificate‑resource admission continuously using server dry runs. The rolling strategy permits one surge Pod and zero unavailable Pods; the disruption budget keeps one replica available during voluntary eviction.

## Cluster‑topology updates tying webhook to Harbor mirror references

In `openwiki/architecture/cluster-topology.md` the webhook entry now mentions that the cert‑manager CA injector and webhook use Harbor mirror references, and that during manual Harbor‑unavailable recovery the webhook also needs its same‑digest upstream reference. The topology note also records that both webhook replicas should run on distinct hosts with a disruption budget, and that each handoff should be verified using the webhook rollout and recovery procedure.

## Rollout verification is still pending; next check is a dry‑run on a test node

The merged code changes the documentation and topology description; they do not yet prove that the webhook pods are running on separate `6gi-plus` nodes in the cluster. Before rollout I should confirm on the homelab that the two webhook replicas are scheduled on distinct eligible hosts, that each has the reserved 25m CPU and 48Mi memory, and that a full Harbor digest pull succeeds on both. If any check fails, the next step is to correct capacity (e.g., adjust node labels or resource requests) rather than assume the documentation alone is sufficient.

## Platform teams can stage webhook spreading with Harbor verification

A team facing a similar admission‑service migration can stage the spread by first labeling eligible nodes with the batch‑memory tag, then adding the webhook replica spec with the reserved resources, and finally running a canary rollout that pulls the exact Harbor digest on each new host. Verifying the digest before the original pod retires keeps the admission path consistent and gives a predictable interruption window.
