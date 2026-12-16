---
layout: post
title: "Pulling the Argo CD notifications controller through Harbor"
date: 2026-12-15 18:51 -0800
categories: [Homelab]
tags: [homelab, argo-cd, harbor, notifications]
author: rodman
---

I pulled the Argo CD notifications controller image through the internal Harbor registry, aligning its pull path with the shared release and adding explicit recovery steps for future hand‑offs.

## Harbor‑mediated image pull for notifications

The notifications controller now resolves its image from Harbor via `notifications.image.repository`. The change pins the controller to the shared release version and records the resolved digest for the running controller, eligible node caches and Harbor pull verification.

## Recovery procedure for the notifications controller

If the controller needs to be restarted, the runbook checks the Harbor mirror digest, confirms the image ID matches the running pod, verifies the controller is Ready, and ensures no other Argo CD controllers are shifted. The previous image is preserved until diagnostics are collected and a roll‑back is reviewed.

## Platform‑team pattern for controller hand‑off

A platform team can adopt the same approach: pull the controller through a central registry, record the digest, keep the release version shared across controllers, and gate restarts on digest verification rather than on image tag alone.
