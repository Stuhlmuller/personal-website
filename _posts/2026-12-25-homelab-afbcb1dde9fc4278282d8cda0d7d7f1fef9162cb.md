---
layout: post
title: "Deploying a Recommendation‑Only VPA Controller for Hot Workloads"
date: 2026-12-25 23:09 -0800
categories: [Homelab]
tags: [homelab, vpa, recommender, vertical-pod-autoscaler, resource-management]
author: rodman
---

The latest commit adds a recommendation‑only Vertical Pod Autoscaler (VPA) controller that focuses on hot workloads, and it introduces VPA targets for key services in the homelab stack.

## Deploying the recommendation‑only VPA controller

We added a dedicated ServiceAccount named `` `vpa-recommender` `` in the `` `kube-system` `` namespace and a matching `` `ClusterRole` `` that grants the controller read‑only access to metrics, pods, nodes, limit ranges, and VPA objects. This design lets the controller evaluate resource requests for hot workloads without performing any patching itself, which reduces contention and improves stability.

## Adding VPA targets for critical services

The new `` `targets.yaml` `` file defines three VerticalPodAutoscaler resources—`` `n8n` ``, `` `harbor-core` ``, and `` `argocd-repo-server` ``—each annotated with `` `argocd.argoproj.io/sync-wave: "1"` `` to control rollout ordering. These targets point at the respective Deployments and are set to `` `Off` `` update mode, ensuring the VPA only recommends scaling actions while the applications remain operational.

## Integrating the stack and verification

The `` `stack.hcl` `` file was extended with shared defaults and a dependency on the metrics‑server ArgoCD module, while the `` `kustomization.yaml` `` now references the recommender and target manifests. CI validated the updated manifests, and after deployment we observed the `` `vpa-recommender` `` pod running steadily and the VPA resources applied without causing pod restarts, confirming the recommendation‑only approach works as intended.
