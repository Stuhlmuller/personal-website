---
layout: post
title: "Retire Temporary Pocket ID Requester Provisioning Key"
date: 2026-12-27 11:13 -0800
categories: [Homelab]
tags: [homelab, pocket-id, kubernetes, security, provisioning]
author: rodman
---

I removed a temporary provisioning key and its volume mount from the Pocket ID server deployment. The change retires a short-lived static API key file that was only intended during initial requester setup, reducing the permanent attack surface of the workload.

## Remove Static API Key File and Pilot Volume Mount

I deleted four lines from `clusters/homelab/apps/pocket-id/server.yaml`. The removed environment variable pointed at a temporary static API key file used only during initial requester provisioning. I also removed the corresponding volume mount that exposed that file to the container. Neither should remain in the running workload after provisioning is complete.

## What the Push Establishes

The change summary shows one modified file, zero additions, and four deletions in `clusters/homelab/apps/pocket-id/server.yaml`. The commit subject is `Retire temporary Pocket ID requester provisioning key (#3878)`. This is merged code, not yet a runtime verification result. I still need to confirm the rollout completes and the Pods start without the old mount.

## Next Check and Reuse Pattern

I will watch the Pocket ID Deployment rollout to ensure no Pod references the removed environment variable or mount path. If the rollout stays healthy, the workload no longer carries the temporary provisioning key material. Other teams can use the same pattern when retiring short-lived credentials: delete the environment variable, remove the volume mount, commit the YAML change, and verify the rollout before considering the secret fully retired.
