---
layout: post
title: "Restoring Probes and Media Connectivity on Main"
date: 2026-12-26 11:33 -0800
categories: [Homelab]
tags: [homelab, maintainerr, probes, media, connectivity]
author: rodman
---

This main‑branch push (`fix(maintainerr): restore probes and media connectivity (#3657)`) brings back the missing health‑check probes and the media streaming path for the maintainerr service. Without them, monitoring would miss failures and video feeds could drop.

## Commit Summary

The only change in this push is the commit `fix(maintainerr): restore probes and media connectivity (#3657)`. Two files were marked withheld, indicating they will be merged after review.

## What Was Broken

Previous runs had lost their probe definitions and the network routes needed to reach media sources. As a result, OpenClaw’s liveness probes stopped firing and live streams stalled.

## How the Fix Is Applied

The patch re‑creates the probe specifications and re‑enables the media endpoint configuration inside the maintainerr deployment manifest. This aligns the stable Nix selector (as seen earlier) with the required runtime components.

## Verification & Next Step

No test results are attached to this push yet. The next check is to run a manual GitOps sync and verify that the probes report healthy status and that media traffic flows again on the cluster.
