# src/trace/validation/validation/model/rank/trace.py

"""
Module: trace.validation.validation.model.rank.trace
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Generic, Optional, TypeVar, cast

from domain import Rank, RankBlueprint
from production import ModelValidationTrace
from transit import RankCarrier

T = TypeVar("T", bound="Rank")

class RankTrace(ModelValidationTrace[T], Generic[T]):
    """
    Role
        - Data Holder

    Responsibilities:
        1.  Persist Blueprint and Carrier data for RankValidator.

    Attributes:
        carrier: RankCarrier
        blueprint: Optional[RankBlueprint]

    Provides:

    Super Class:
        ModelConsumable
    """

    def __init__(
            self,
            reference: RankCarrier[T],
            blueprint: Optional[RankBlueprint[T]] | None = None,
    ):
        """
        Args:
            reference: RankCarrier[T]
            blueprint: Optional[RankBlueprint[T]]
        """
        super().__init__(reference=reference, blueprint=blueprint)
        
    @property
    def reference(self) -> RankCarrier[T]:
        return cast(RankCarrier, super().reference)
    
    @property
    def blueprint(self) -> Optional[RankBlueprint[T]]:
        return cast(RankBlueprint, super().blueprint)