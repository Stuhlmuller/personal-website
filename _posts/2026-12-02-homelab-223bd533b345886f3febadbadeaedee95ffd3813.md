---
layout: post
title: "Staging a QNAP configuration claim for Maintainerr"
date: 2026-12-02 12:27 -0800
categories: [Homelab]
tags: [homelab, maintainerr, qnap, storage, config-claim]
author: rodman
---

The latest main introduces a staged QNAP config claim for the Maintainerr application, documenting how an empty destination is prepared while the app and its backup jobs continue operating against the local writer. The change adds explanatory notes to the architecture wiki and clarifies row‑count matching across three PostgreSQL databases before cutting over.

## Why the claim exists

A new claim called `maintainerr-config-qnap` is created so that Cleanuparr‑style migration can run without overwriting production data. While the application and the backup workers still use the existing local SQLite writer, the claim stages an empty target and records that the Dec 2 QNAP snapshot passes integrity and foreign‑key checks. This staged approach also enables cross‑worker lock exclusion and rollback recovery on the same export using disposable data.

## Updated architecture wiki entry (`openwiki/architecture/storage-and-state.md`)

The markdown page now contains eight lines describing the staged cutover intent. It explains that the claim is source intent, that the live database relies on SQLite’s DELETE journal, and that the upcoming rehearsal will cover lock exclusion and recovery. Requirements listed include a writable scratch copy of the final stopped‑writer SQLite snapshot, a dedicated PostgreSQL database on QNAP, and private config‑file permissions under the guest mapping.

## Verification and next steps

After applying the GitOps change, run the sync again and confirm the new valueFiles or claim resources appear without error. Watch the Maintainerr pod and backup jobs: they should pick up the staged QNAP claim and proceed with the migration path described above. If the pod restarts or reports missing secrets, re‑run the sync after ensuring the QNAP guest‑mapping permissions are correct.
