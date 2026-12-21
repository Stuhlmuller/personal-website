---
layout: post
title: "Isolate NORA cache on QNAP and tighten nora network policies"
date: 2026-12-20 18:06 -0800
categories: [Homelab]
tags: [homelab, nora, cache, security, cilium]
author: rodman
---

I introduced an isolated NORA cache on the QNAP NFSv4.1 claim, created dedicated ServiceAccounts, applied restrictive security contexts, and expanded default deny rules so that workloads cannot inherit unrestricted access while their policies are being defined.

## New isolated NORA cache definition files

The push adds `clusters/homelab/apps/nora/identity.yaml` declaring a Namespace and ServiceAccount `nora`. A second ServiceAccount `nora-check` is created. `values.yaml` sets the chart to release version 0.4.34 in namespace `nora`, with a single replica, Recreate strategy, and strict security settings such as `fsGroup: 1000`, `runAsNonRoot: true`, `readOnlyRootFilesystem: true`, and `allowPrivilegeEscalation: false`. Persistence uses the QNAP NFS storage class.

## Hardened nora security and network isolation

The new `policy.yaml` defines a `nora-default-deny` NetworkPolicy that denies all Ingress and Egress for every pod, paired with a STRICT mTLS `PeerAuthentication` (`nora-strict`). An `AuthorizationPolicy` allows only the `nora` application to forward traffic on port 4000. A Cilium `CiliumNetworkPolicy` enforces ambient mode, endpoint selector matching `app.kubernetes.io/name: nora` and `io.cilium.k8s.policy.serviceaccount: nora-check`, with restricted egress to kube-system. The Helm chart also adds `podSecurityContext` limits: `capabilities.drop: [ALL]`, `seccompProfile.type: RuntimeDefault`, and `automountServiceAccountToken: false`.

## Harbor OCI runbook – non‑OCI package cache qualification

I updated `openwiki/operations/harbor-oci.md` with a new "Non‑OCI package cache qualification" section. It outlines staging the NORA release as a cluster‑only cache, verifying restricted Pod admission, ambient enrollment, and the GHCR proxy reader before installation. Steps include creating a tokenless `nora-check` Pod to test mTLS on port 4000, confirming denial from other identities, performing cold npm/PyPI/Maven installs, recording package hashes and memory usage, and restarting on a different node if needed. Cache content is disposable and must never be reused after upstream policy restoration.
