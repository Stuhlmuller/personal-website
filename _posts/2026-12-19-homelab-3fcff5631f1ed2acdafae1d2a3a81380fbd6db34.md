---
layout: post
title: "Reuse OpenWiki Validation Inputs in CI"
date: 2026-12-19 22:05 -0800
categories: [Homelab]
tags: [homelab, ci, openwiki, performance]
author: rodman
---

I refactored the OpenWiki CI check to compute prose once per document and cache the retired‑path test, reducing redundant file reads and improving pipeline throughput.

## Prose Caching Implementation

The script now imports `functools.cache` and builds a `document_prose` mapping each markdown path to its pre‑computed prose object. Subsequent calls within `check` retrieve the cached value instead of re‑running the prose transformer, which cuts the per‑run cost especially when many pages are scanned.

## Retired‑Path Guard with Cache

A new `points_to_retired` function is wrapped with `@cache` so that the `is_relative_to(retired)` test is evaluated once per unique candidate. This prevents the same path from being resolved repeatedly and makes the intent explicit: any markdown link that resolves under the retired directory is rejected early.

## Variable Renaming for Clarity

The local variable previously named `candidate` in the retired‑path check was renamed to flow through the cached helper, and the `body` assignment now references `document_prose[page]` directly. These renames make the data flow clearer without changing external behavior.

## Verification Status and Reuse

The code changes are merged, but end‑to‑end verification of the prose cache and retired‑path logic remains pending. The next check is to run the CI pipeline and confirm that run times decrease and that no false positives arise from the cached test. A platform team could reuse this pattern—compute expensive transformations once, cache the result, and guard against stale references—in any CI script that repeatedly processes the same set of markdown or YAML files.
