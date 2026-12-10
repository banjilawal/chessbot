# src/trace/validation/model/path/trace.py

"""
Module: trace.validation.model.path.trace
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from domain import Path, PathBlueprint
from trace import ModelValidationTrace
from transit import PathCarrier


class PathTrace(ModelValidationTrace[Path]):
    """
    Role
        - Data Holder

    Responsibilities:
        1.  Persist Blueprint and Carrier data for PathValidator.

    Attributes:
        carrier: PathCarrier
        blueprint: Optional[PathBlueprint]

    Provides:

    Super Class:
        ModelValidationTrace
    """

    def __init__(
            self,
            reference: PathCarrier,
            blueprint: Optional[PathBlueprint] | None = None,
    ):
        """
        Args:
            reference: PathCarrier
            blueprint: Optional[Blueprint[Path]]
        """
        super().__init__(reference=reference, blueprint=blueprint)
        
    @property
    def reference(self) -> PathCarrier:
        return cast(PathCarrier, super().reference)
    
    @property
    def blueprint(self) -> Optional[PathBlueprint]:
        return cast(PathBlueprint, super().blueprint)