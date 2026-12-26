---
layout: post
title: "Scoped Harbor Readers for GHCR and Quay Charts in Renovate"
date: 2026-12-26 05:08 -0800
categories: [Homelab]
tags: [homelab, renovate, harbor, ghcr, quay, kubernetes]
author: rodman
---

The latest main push adds two new entries to `renovate.json` so that Renovate looks up GHCR and Quay charts through Harbor’s scoped readers rather than default sources, keeping our homelab chart references consistent during updates.

## Implementation Details

I inserted two objects into the `renovate.json` file under the `lookupCharts` key. Each object defines a description, sets `matchManagers` to `custom.regex`, specifies `matchDatasources` as `docker`, and provides a `matchFileNames` pattern pointing at `IaC/homelab/us-west-2/apps/*/stack.hcl`. One entry handles GHCR charts via Harbor’s GHCR reader, the other handles Quay charts via Harbor’s Quay reader.

## Evidence from Patch Excerpts

The diff shows the added lines beginning with `+    {` and details the new descriptions and match rules for both GHCR and Quay chart lookups, confirming the intended scope of the change.

## Effect on Homelab Workflows

Operators running `renovate` or CI pipelines will now resolve chart dependencies by consulting Harbor’s scoped readers, which aligns with our us‑west‑2 infrastructure and prevents mismatched chart versions during node drains or image upgrades.

## Verification and Next Check

The commit is merged (`fix(renovate): use the scoped Harbor readers for GHCR and Quay charts (#3585)`). Runtime verification is pending; the next step is to trigger a local `renovate` cycle after a media backup and confirm that the chart lookups return the expected resources without errors.
