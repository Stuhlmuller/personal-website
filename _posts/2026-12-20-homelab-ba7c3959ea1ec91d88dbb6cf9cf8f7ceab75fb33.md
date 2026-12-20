---
layout: post
title: "Remove static policy checks from Terragrunt Apply to keep CI fast and reliable"
date: 2026-12-20 14:01 -0800
categories: [Homelab]
tags: [homelab, ci, terraform, workflow, policy, gitops]
author: rodman
---

I fixed the Terragrunt Apply workflow so that static policy validation is performed in CI instead of being duplicated inside the Apply step. The commit, `fix(ci): keep static policy checks out of Terragrunt Apply (#2965)`, removes the static-policy job, adds a SHA check, and updates documentation to clarify responsibilities.

## Rationale for moving static validation to CI

Static policy checks belong in a single, reusable CI job rather than being re‑executed for every Terragrunt Apply. By keeping them in CI, we avoid duplicated effort, reduce the chance that a policy change is missed in one place, and make the Apply step faster and less error‑prone.

## Changes in the Terragrunt Apply workflow

The workflow now starts with an environment variable EXPECTED_SHA and runs a simple test that the current SHA matches the requested one before invoking `scripts/ci/terragrunt-current-main.sh`. The static‑policy job that previously used `deployment-checks.yml` has been removed, and the `scripts/ci/offline-checks.sh` script no longer looks for a static‑policy job in the workflow file. This aligns the Apply step with the CI‑owned validation described in the updated guides.

## Documentation and verification impact

The architecture and guides now state that CI owns static validation and that Terragrunt Apply only verifies the requested commit is current `main` before using production credentials. All apply modes, including targeted and full retirement, rely on the CI `repo` job for offline and static security checks, eliminating the need to repeat that suite during Apply. The next scheduled CI run will show the reduced runtime and confirm that the static checks are no longer duplicated.
