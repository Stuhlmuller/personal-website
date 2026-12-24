---
layout: post
title: "Admit Only the Dedicated Tailnet Proxy for Pocket ID Protected Setup"
date: 2026-12-23 20:59 -0800
categories: [Homelab]
tags: [homelab, pocket-id, tailnet, identity, rego, kubernetes]
author: rodman
---

This push tightens the admission control for Pocket ID setup by requiring the dedicated Tailnet proxy to handle the protected enrollment after a successful Basic authentication challenge. It also strips out the broad matchExpressions that let any Tailscale source proceed, forcing a full re‑sync of the Rego policy to explicitly deny all non‑proxy sources again.

## Runbook Changes – New Enrollment Workflow

I edited `openwiki/runbooks/pocket-id.md`. The runbook now tells an authorized Mac on Tailscale to copy the temporary enrollment password directly to the clipboard, use a private browser window for the prompt, paste the password, then clear the clipboard. Before opening the dedicated proxy, HTTPS requests to `/signup/setup` and `/api/signup/setup` return 401 unless the Basic challenge succeeds. After verification, the proxy is permitted and the listener is reopened once the tunnel passes security checks.

## Rego Policy Fix – Remove Overly Permissive MatchExpressions

In `policy/kubernetes.rego` I removed the entire `matchExpressions` block that matched every Tailscale source and re‑synced the policy to explicitly deny all Tailscale entries. The `staged_gateways` list now contains only `home-assistant` and `immich`, while Pocket ID’s own Gateway publishes its private DNS. Access to the setup endpoint is therefore limited to the dedicated Tailnet proxy after Basic auth validation.

## Verification Steps – Testing Denial and Timeout Recovery

These code changes are merged, not yet deployed. I still need to confirm that a request without Basic auth gets a 401, that the dedicated proxy accepts the authenticated session, and that the API stops timing out. I will run the enrollment flow from a fresh private session, inspect container logs, and verify that public signup remains disabled. The next check is to monitor the tailnet tunnel for a clean 401 response before reopening the listener.

## Transfer to Platform Engineering – Identity Provider Admission Control

A platform team could adopt the same pattern when introducing another identity provider: publish private DNS via the provider’s own Gateway, enforce HTTP Basic authentication on the setup routes, keep network deny rules until an authenticated request proves success, and update staged gateway lists so the provider does not appear as a generic staging target.
