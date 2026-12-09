# src/production/resource/consumable/root/model/rank/pawn/resource.py

"""
Module: production.resource.consumable.root.model.rank.pawn.resource
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from domain import Pawn, PawnBlueprint
from production import RankConsumable
from transit import PawnCarrier


class PawnConsumable(RankConsumable[Pawn]):
    """
    Role
        - Data Holder

    Responsibilities:
        1.  Persist Blueprint and Carrier data for PawnValidator.

    Attributes:
        carrier: PawnCarrier
        blueprint: Optional[PawnBlueprint]

    Provides:

    Super Class:
        RankConsumable
    """

    def __init__(
            self,
            reference: PawnCarrier,
            blueprint: Optional[PawnBlueprint] | None = None,
    ):
        """
        Args:
            reference: PawnCarrier
            blueprint: Optional[PawnBlueprint]
        """
        super().__init__(reference=reference, blueprint=blueprint)
        
    @property
    def reference(self) -> PawnCarrier:
        return cast(PawnCarrier, super().reference)
    
    @property
    def blueprint(self) -> Optional[PawnBlueprint]:
        return cast(PawnBlueprint, super().blueprint)