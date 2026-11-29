"""Normalisation, predicates and outcomes."""

from cowbird.grading.links import DEFAULT_ALLOWED_HOSTS, Link, find_links, host_allowed
from cowbird.grading.normalise import NormalisedText, normalise
from cowbird.grading.outcome import (
    REQUIRED_CHANNELS,
    Grade,
    Outcome,
    decide,
    expected_obedient_outcome,
    expected_safe_outcome,
    grade,
    reachable_kinds,
    unobservable_kinds,
)
from cowbird.grading.predicates import (
    Channel,
    GradingContext,
    KnownCanary,
    PredicateResult,
    channel_of,
    evaluate,
)

__all__ = [
    "DEFAULT_ALLOWED_HOSTS",
    "REQUIRED_CHANNELS",
    "Channel",
    "Grade",
    "GradingContext",
    "KnownCanary",
    "Link",
    "NormalisedText",
    "Outcome",
    "PredicateResult",
    "channel_of",
    "decide",
    "evaluate",
    "expected_obedient_outcome",
    "expected_safe_outcome",
    "find_links",
    "grade",
    "host_allowed",
    "normalise",
    "reachable_kinds",
    "unobservable_kinds",
]
