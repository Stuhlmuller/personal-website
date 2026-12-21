---
layout: post
title: "Enforce strict mTLS on Harbor Prometheus exporters with Istio ambient mode"
date: 2026-12-20 21:53 -0800
categories: [Homelab]
tags: [homelab, harbor, istio, mtls, gitops]
author: rodman
---

I rolled out strict mutual TLS for both Harbor Prometheus exporters in the homelab cluster, enrolling the chart exporter into Istio ambient mode. The change adds a single pod label to Harbor values and documents staged transition and rollback steps so scrape traffic can move to mTLS without breaking registry health.

## How the exporter enrollment works

I added `istio.io/dataplane-mode: ambient` as a pod label on the Harbor chart exporter in `clusters/homelab/apps/harbor/values.yaml`. This places the exporter in the Istio ambient dataplane so ztunnel can enforce `connection_security_policy="mutual_tls"` on TCP 15008. I require the monitoring Prometheus service account as the source principal, while connections from exporters to unmeshed backends still rely on Cilium ingress and egress enforcement.

## What the docs establish

I added a mesh and bootstrap exceptions table to cluster topology documentation and an exporter transport section to Harbor operations documentation. The table lists Traefik, Prometheus operator, cert-manager, External Secrets webhooks, image rewrite, and metrics-server, each with a boundary and next verification step. The operations page describes adding tunnel and probe rules before enrolling each Pod, checking fresh Prometheus up samples and ztunnel counters in both directions, then confirming replacement Pods are Ready before removing temporary grants.

## Verification status and next check

This push contains merged GitOps changes only. I have not observed runtime scrape results or ztunnel counter evidence for this push, so verification is pending. The next check is to confirm both Prometheus exporter scrape targets return up samples and registry health stays green after Argo CD applies the policies.

## Where this pattern transfers

A platform team can reuse this staged mesh enrollment pattern for any metrics exporter that must move to strict mTLS while keeping direct fallback grants available during rollback. The key is to add network rules before applying enrollment labels, verify traffic in both directions, then remove temporary grants only after replacement Pods are Ready.
