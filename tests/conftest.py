"""Shared pytest fixtures and hypothesis configuration."""

from __future__ import annotations

from hypothesis import HealthCheck, settings

# A "fast" profile for local runs and a "ci" profile that runs more examples.
# Activate via:  HYPOTHESIS_PROFILE=ci pytest
settings.register_profile(
    "default",
    deadline=200,
    max_examples=50,
    suppress_health_check=[HealthCheck.too_slow],
)
settings.register_profile(
    "ci",
    deadline=400,
    max_examples=200,
)
settings.load_profile("default")
