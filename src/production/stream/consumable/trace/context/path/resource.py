# src/production/stream/trace/context/path/resource.py

"""
Module: production.stream.trace.context.path.resource
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from domain import PathContext, PathContextBlueprint
from production import ContextTrace
from transit import PathContextCarrier


class PathContextTrace(ContextTrace[PathContext]):
    """
    Role
        - Data Holder

    Responsibilities:
        1.  Persist ContextBlueprint and ContextCarrier data for PathValidator.

    Attributes:
        contextCarrier: PathContextCarrier
        blueprint: Optional[PathContextBlueprint]

    Provides:

    Super Class:
        ContextConsumable
    """

    def __init__(
            self,
            reference: PathContextCarrier,
            blueprint: Optional[PathContextBlueprint] | None = None,
    ):
        """
        Args:
            reference: PathContextCarrier
            blueprint: Optional[ContextBlueprint[Path]]
        """
        super().__init__(reference=reference, blueprint=blueprint)
        
    @property
    def reference(self) -> PathContextCarrier:
        return cast(PathContextCarrier, super().reference)
    
    @property
    def blueprint(self) -> Optional[PathContextBlueprint]:
        return cast(PathContextBlueprint, super().blueprint)