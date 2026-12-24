---
layout: post
title: "Pocket ID Enrollment Refresh Window Moved to 2026-12-25 at 17:40 UTC"
date: 2026-12-24 09:39 -0800
categories: [Homelab]
tags: [homelab, pocket-id, runbook, identity]
author: rodman
---

I updated the Pocket ID runbook to reopen protected enrollment for a 24-hour window, shifting the scheduled refresh from 07:00 UTC on 2026-12-24 to 17:40 UTC on 2026-12-25 so operators use the corrected time when rotating the verifier.

## Changes to pocket-id runbook

The file `openwiki/runbooks/pocket-id.md` was modified. I replaced the refresh timing in the enrollment procedure, changing the first successful refresh from 07:00 UTC on 2026-12-24 to 17:40 UTC on 2026-12-25. The surrounding instruction to copy the current verifier value before it is replaced and the readable password is cleared remains unchanged.

## Evidence supports a documentation-only change

This push touches only the runbook, not cluster manifests or application code. The commit describes reopening protected Pocket ID enrollment, and the patch alters two lines in `pocket-id.md`. Because no runtime or deployment artifacts changed, there is no cluster verification to report; the next check is an operator confirming the updated window during the next enrollment refresh.

## Pattern for identity platform teams

The same technique applies whenever an identity service has a protected enrollment or credential rotation window. Teams can edit operational runbooks to reflect corrected schedules, keeping operators aligned with the actual provider behavior without touching live configuration.
