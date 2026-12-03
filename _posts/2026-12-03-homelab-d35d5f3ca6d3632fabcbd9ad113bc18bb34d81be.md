---
layout: post
title: "Prune the retired Octelium public connector after the public-tunnel cutover"
date: 2026-12-03 03:57 -0800
categories: [Homelab]
tags: [homelab, gitops, ingress, tailnet, ci]
author: rodman
---

This push removes the retired Octelium public connector from the codebase now that the public-tunnel replacement is serving the retained routes. The cutover documentation is pruned, the tailnet ingress runbook records the drained state, and CI tests are rewritten to assert the reduced dataplane and unchanged route list against the replacement connector.

## Cutover documentation pruned to reflect completed migration

The `clusters/homelab/apps/traefik/CUTOVER.md` file drops the detailed step-by-step for withdrawing Octelium and Cordium hostnames, keeping the incumbent Cloudflare connector at zero replicas, and verifying DNS baselines. The remaining text focuses on the post-cutover state: the native DNS reconciliation scope and the apex MX/TXT preservation. The historical public DNS deletion inventory stays fixed as a record.

## Tailnet ingress runbook records the drained incumbent

The `openwiki/runbooks/tailnet-ingress.md` patch adds a marker that the `octelium-public` Application preserves its namespace while Terragrunt dependencies are rewired. The retired connector, its runtime credentials, and the duplicate Bazel cache have been removed. Kuma keeps the paused monitor history. Private application URLs continue to route through Traefik on the tailnet, independent of the public connector.

## CI tests now assert the replacement connector exclusively

The network policy peers test swaps `octelium-public` for `public-tunnel` in the egress policy lookup and drops the emergency dataplane peer expectations that mirrored the old pod selector. The public-tunnel connector test is simplified: it no longer compares old vs new routes, but asserts that the retained hostname set matches the expected `RETAINED` constant and that the catch-all 404 service route remains the final entry. The offline checks script iterates over `public-tunnel` instead of `octelium-public` for configmap validation.

## Platform pattern for retiring a shared ingress connector

I pruned the cutover runbook once the replacement was verified, updated the steady-state runbook to document the drained incumbent, and rewrote the contract tests to reference only the live connector. A team can reuse this pattern when migrating between tunnel providers or connector generations: keep the cutover doc until the new path is proven, then collapse it to a historical note while the test suite encodes the new steady state.
