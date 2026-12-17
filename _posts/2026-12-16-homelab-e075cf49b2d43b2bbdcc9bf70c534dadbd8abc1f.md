---
layout: post
title: "Rendering Istio, Cert‑Manager and NFS charts from Harbor"
date: 2026-12-16 17:37 -0800
categories: [Homelab]
tags: [homelab, istio, cert-manager, nfs, harbor, gitops, charts]
author: rodman
---

This push renders the Istio, Cert‑Manager and NFS charts from Harbor, adds explicit inputs for the Istio source files, and tightens the Harbor OCI runbook to prevent accidental rollout of unrelated chart components. It also introduces a hold on platform‑storage sync until the child application’s source, chart version, provisioner and storage class are verified, and updates the offline‑checks script to run after chart rendering.

## Istio stack.hcl inputs

The patch modifies `IaC/homelab/us-west-2/apps/istio/stack.hcl` by inserting explicit `inputs` entries for each Istio package, pointing them at the updated chart repository URLs. It removes the previously active separate upgrade proposal and marks it inactive, forcing a single release of all five Istio packages. This ensures rendered objects match the intended chart versions and avoids drift between the source and deployment.

## Harbor OCI runbook clarification

In `openwiki/operations/harbor-oci.md` the author adds a note that the Istio sources referenced in the stack file should use the same Harbor chart mirror. It instructs to keep upstream addresses in the publication catalog, treat the five Istio packages as one release, and hold platform‑storage sync before applying the Git change. Reconciliation now targets only the child Application, verifying its source, chart version, provisioner, and storage classes and bindings before releasing the hold. A reviewed source revert is required for rollback.

## Offline checks integration

The script `scripts/ci/offline-checks.sh` was extended with six lines that invoke the offline validation suite after chart rendering completes. Previously these checks ran before rendering; moving them later guarantees that the rendered Istio/Cert‑Manager/NFS manifests pass before CI proceeds, reducing false negatives caused by missing network access during early tests.

## Harbor image charts JSON

`scripts/config/harbor-image-charts.json` was edited to correct seven lines, aligning the `name`, `version`, and `appVersion` fields under the `imageCharts` key. The diff shows removal of duplicate entries and addition of required `provisioner` and `storageClass` bindings. Accurate chart metadata is essential for Argo CD to create the correct resources when the charts are rendered.
