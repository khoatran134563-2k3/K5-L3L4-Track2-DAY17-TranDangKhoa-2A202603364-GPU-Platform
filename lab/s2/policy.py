"""Section 2 · autoscaling policies.  YOU EDIT THIS FILE (policy_queue).

A policy is called every DECIDE_EVERY seconds with an observation and a dict it may use
as memory. It returns the number of workers it wants (the controller clamps to [MIN, MAX]).

    Obs fields:
      t            seconds since start
      waiting      tasks in the queue, not started
      running      tasks being served right now
      ready        workers that finished cold start and take work
      starting     workers still in cold start (they cost money, serve nothing)
      cpu          mean CPU utilisation of ready workers, 0..1
      cold_s       cold start of one worker, seconds (from your Section 1 result)
      capacity     tasks/s one ready worker can serve
"""
from __future__ import annotations

import math
from dataclasses import dataclass

MIN_WORKERS, MAX_WORKERS = 1, 16
DECIDE_EVERY = 5


@dataclass
class Obs:
    t: float
    waiting: int
    running: int
    ready: int
    starting: int
    cpu: float
    cold_s: float
    capacity: float


def policy_cpu(obs: Obs, mem: dict) -> int:
    """Baseline, shaped like the Kubernetes HPA: desired = ceil(current * metric / target),
    tolerance 10 %, scale-down only after the recommendation has stayed lower for 30 s."""
    target, tol, window = 0.60, 0.10, 30
    current = obs.ready + obs.starting
    ratio = obs.cpu / target
    desired = current if abs(ratio - 1) <= tol else math.ceil(current * ratio)
    hist = mem.setdefault("recs", [])
    hist.append((obs.t, desired))
    mem["recs"] = hist = [(t, d) for t, d in hist if obs.t - t <= window]
    if desired < current:
        desired = max(d for _, d in hist)
    return desired



def policy_queue(obs: Obs, mem: dict) -> int:
    """Queue-based autoscaling with cold-start awareness."""

    current = obs.ready + obs.starting

    # Estimate how much work a worker can clear per interval.
    capacity = max(obs.capacity, 1e-9)
    horizon = max(DECIDE_EVERY, obs.cold_s)

    # Estimate the workers needed for queued work.
    queued_workers = math.ceil(
        obs.waiting / (capacity * horizon)
    )

    # Include workers needed for tasks already running.
    desired = obs.running + queued_workers

    # Account for workers that are still starting.
    if obs.waiting > 0:
        desired = max(
            desired,
            min(current, obs.running + obs.starting)
        )

    desired = max(MIN_WORKERS, min(MAX_WORKERS, desired))

    # Scale up immediately.
    if desired >= current:
        mem.pop("low_since", None)
        return desired

    # Delay scale-down to avoid repeated cold starts.
    cooldown = max(30, 2 * obs.cold_s)

    low_since = mem.setdefault("low_since", obs.t)

    if obs.t - low_since < cooldown:
        return current

    return desired


POLICIES = {"cpu": policy_cpu, "queue": policy_queue}
