---
layout: post
title: "Documenting Cross-node Uptime Kuma Recovery and WAL Limits in Storage Architecture"
date: 2026-12-24 09:19 -0800
categories: [Homelab]
tags: [homelab, kubernetes, storage, documentation]
author: rodman
---

The recent documentation update adds clear guidance on cross-node Uptime Kuma recovery and write-ahead log limits, improving our ability to verify backups and maintain state consistency across nodes.

## Cross-node Uptime Kuma Recovery Process

I added a dedicated section to the architecture storage-and-state.md file that describes how to perform a cross-node restore of Uptime Kuma state. The process keeps the original image, uses a disposable pod on a different worker, and requires the backup claim to be mounted read-only. Verification steps include checking the image digest, confirming ConfigMaps, and ensuring the Cilium endpoint enforces policy without egress. This documentation prevents silent failures when restoring state after a node loss.

## WAL Limits and Backup Verification

The update also expands the verification checklist to include write-ahead log (WAL) limits and backup claim validation. It requires the backup claim to stay bound, monitors heartbeat and count metrics, and confirms that the verifier container's private JSON matches the successful backup job's receipt. These checks ensure that backups are reliable and that the live database remains in a consistent state until a supported migration occurs.

## Storage NFS Guide Revision

The storage-nfs.md guide was updated to reference the new cross-node Uptime Kuma recovery section and to note the WAL considerations for SQLite databases. This alignment ensures that operators see consistent instructions across both the architecture overview and the operational guide, reducing confusion during recovery events.
