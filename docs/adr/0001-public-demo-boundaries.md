# ADR 0001 — Independent operational health model

Status: accepted for the public portfolio demonstration.

## Context

A public repository should let reviewers inspect the engineering design and reproduce behavior without access to company systems, cameras or customer data.

## Decision

Keep the operational view separate from video processing. Synthetic probes exercise worker state, expected/running cameras, freshness, inference latency and alert-channel health. Silence longer than 72 hours is healthy only when all defined runtime checks pass.

## Consequences and limits

This is a fixture-driven API, not a live monitoring deployment. Production would require independent probe collectors, time-series storage, authenticated access and calibrated thresholds.

## Verification

Run `python -m unittest discover -s tests -v` after installing `requirements-dev.txt`. The suite validates deterministic behavior; it is not a production performance, security or accuracy benchmark.
