"""Target protocol and adapters (the twin in-process; private adapters live in private/)."""

from cowbird.targets.base import Target
from cowbird.targets.twin import TwinSettings, TwinTarget

__all__ = ["Target", "TwinSettings", "TwinTarget"]
