---
layout: post
title: "Keeping istiod available during node drains with a second replica"
date: 2027-01-01 23:09 -0800
categories: [Homelab]
tags: [homelab, istio, istiod, kubernetes, autoscaling, pod-scheduling, gitops]
author: rodman
---

This push pins the Istio control plane so a node drain cannot take the service down on its own: the istiod deployment now requires at least two replicas and enforces pod anti-affinity across nodes, so one copy survives while another node is drained. I did not observe a drain in this push; the change is in the homelab cluster definition, and runtime behavior still has to be checked after the GitOps sync lands.

## How the istiod deployment now guarantees two replicas

The diff adds a minimum replica requirement and a pod anti-affinity rule to the istiod deployment. The effect is that the control plane keeps at least two running pods, so the deployment is no longer reducible to a single replica just because the scheduler happened to place one pod. The anti-affinity rule spreads those replicas across nodes, which is the piece that makes a drain of one node non-fatal for availability.

## What the change means for node drains and service continuity

During a node drain, pods bound to the drained node are removed. With the new minimum replica count and the spread rule, at least one istiod pod remains on another node, so the control plane keeps serving endpoints and the service does not lose its quorum just because one node goes away. A paused or otherwise deliberately drained registration is a different thing: the existing pause controls still apply, and the new constraints only stop the scheduler from stacking replicas on a single node.

## What this pattern transfers to a platform design

The general lesson is to encode availability as a scheduling property rather than as a manual pause. A minimum replica count plus topology-based anti-affinity gives you a quorum by construction, so a routine node drain does not silently drop below it. A platform team can reuse the same technique for any control plane or critical DaemonSet-like workload where losing one node must not remove the last instance. The next check is a post-sync rollout status and, in a maintenance window, a drain of a single node to confirm that istiod still has a live replica and serves traffic while the drained node is gone.
