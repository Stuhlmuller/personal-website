---
layout: post
title: "Retire `octelium-rscstore-backup` Operator and Clean Up Related Docs"
date: 2026-12-05 23:22 -0800
categories: [Homelab]
tags: [homelab, octelium, rscstore, gitops, documentation]
author: rodman
---

This main push removes the deprecated `octelium-rscstore-backup` operator unit, its GitHub OIDC role, and linked publisher workflow, replaces stale NFS backup instructions, and updates documentation so native imports retain their full repository paths while Grafana alerts cover all critical backups.

## Operator unit retirement for `octelium-rscstore-backup`

The patch deletes the entire `octelium-rscstore-backup` operator definition. The IAM role and its permission boundary stay in state, but it no longer declares an inline publication policy or requires the `github-iac` environment. The role now explicitly denies the former GitHub OIDC environment subject and limits permissions to the bare minimum, preventing accidental exposure. A shared versioned backup bucket remains separate from the retired publisher, preserving historical recovery options.

## End of Octelium PostgreSQL backup schedule and retained archive guidance

The storage NFS documentation notes that the Octelium PostgreSQL backup schedule has finished with the workload’s retirement. Daily verified logical backups at 02:30 UTC continue for 14 days, creating a logical-recovery checkpoint stored on a QNAP export. Any remaining QNAP archives rely on the NAS; approved recovery from them follows the link in `application-recovery.md#retained-octelium-archives`. Grafana now warns when media, Octelium, or PostgreSQL restores exceed a 30‑hour gap without success, covering Deluge, Radarr, Sonarr configurations and other media dumps.

## Documentation updates in `docs/operator-infrastructure.md` and `docs/storage-nfs.md`

Both markdown files were trimmed: the `octelium-rscstore-backup` section was replaced by a brief note that the operator unit retains its IAM role and boundaries, while the storage NFS file expands the backup‑age alert to include Deluge, Radarr, Sonarr and additional media PostgreSQL dumps. The changes remove outdated references to Octelium publisher instructions and clarify that the shared versioned backup bucket stays independent from the retired publisher.
