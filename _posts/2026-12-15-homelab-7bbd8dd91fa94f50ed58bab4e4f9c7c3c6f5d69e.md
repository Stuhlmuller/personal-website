---
layout: post
title: "Reserving One DNS Fixture Port for Both UDP and TCP"
date: 2026-12-15 04:42 -0800
categories: [Homelab]
tags: [homelab, dns, testing, adguard]
author: rodman
---

I fixed a flaky collision in the `adguard-runtime-test.py` fixture by reserving the DNS stub port on both UDP and TCP before use. An ephemeral UDP port can already belong to an unrelated TCP listener, so treating the two port spaces as interchangeable made setup fail intermittently. This is a test-only change; I did not change production DNS behavior.

## Binding the Fixture as a Paired UDP and TCP Listener

In `bind_upstream_servers` I now try up to `UPSTREAM_BIND_ATTEMPTS`, set to 8, to create the UDP and TCP listeners on the same address and port. If the TCP bind reports `EADDRINUSE`, I release the partial allocation through `ExitStack` and try a fresh reservation; other `OSError` failures, and exhaustion after the final attempt, still propagate. The fixture setup now stores the resulting pair from `bind_upstream_servers(UDP, TCP)` instead of assuming the first UDP choice is also free for `ThreadingTCPServer`.

## Testing the Collision and Retry Path

I added `UpstreamPortAllocationTests` to cover the allocation helper with mocked listeners, including a first attempt that fails with an `EADDRINUSE` collision and a retry that succeeds. The test also checks that the failed attempt is exited and cleaned up before the next reservation. This evidence shows the new test code and its intended collision path, not a test result by itself, so my next check is to run `adguard-runtime-test.py` and confirm the allocation tests and the surrounding DNS runtime tests pass in CI.

## Transferring Paired Reservation to Other Dual-Transport Fixtures

I would use the same pattern for any local stub that must answer on both UDP and TCP at one address and port, such as a resolver double used by client tests on shared CI runners. Reserving the pair together, retrying only on `EADDRINUSE`, and cleaning up partial binds avoids hardcoded ports and reduces flaky setup failures when other jobs happen to occupy the numerically identical TCP port. The transferable lesson is to prove the fixture owns the port on every transport it claims to serve before sending traffic to it.
