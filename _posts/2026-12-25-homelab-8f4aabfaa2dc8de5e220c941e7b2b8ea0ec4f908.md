---
layout: post
title: "Remove Fleet and Sure Argo CD and Entra registrations after runtime prune"
date: 2026-12-25 20:57 -0800
categories: [Homelab]
tags: [homelab, retirement, fleet, sure, gitops]
author: rodman
---

This push completes the Fleet and Sure retirement by removing their Argo CD and Entra registrations. The runtime removal had already happened through GitOps while preserving the namespaces and PVCs for recovery; this change drops the Terraform registration units and leaves archived manifests behind. The commit is the follow-up to the runtime retirement and records the closed state of those registrations.

## Registration removal in the IaC layer

The removed `IaC/homelab/us-west-2/apps/fleet/stack.hcl` and `IaC/homelab/us-west-2/apps/sure/stack.hcl` units defined the Argo CD Applications and their image update dependencies for those two apps. Deleting them removes the registrations and the Fleet identity units, matching the documented plan to remove the Argo registration and Entra units only after the runtime prune was verified.

## Retained namespaces and storage

The active Kustomize sources for Fleet and Sure now contain only the namespace and protected PVCs, so the data is preserved. The updated READMEs state that other manifests are archived reference material and not deployed, and the inventory notes count the retained namespaces and seven NFS-backed PVCs for possible recovery.

## Documentation moves to historical status

Wiki pages were updated to record that the runtime, routes, and registrations for Fleet and Sure are removed or historical. Validation gates, repo rules, SSO notes, and runbooks no longer authorize new setup, enrollment, or identity procedures for those apps.

## Platform engineering lesson

Teams can apply the same technique when a GitOps-managed service is being wound down: keep the storage claims and namespace while the workload prune is verified, then remove the application registration only after the data retention is confirmed, and mark runbooks as historical rather than deleting the recovery path.
