# src/production/resource/consumable/root/model/rank/bishop/resource.py

"""
Module: production.resource.consumable.root.model.rank.bishop.resource
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from domain import Bishop, BishopBlueprint
from production import RankConsumable
from transit import BishopCarrier


class BishopConsumable(RankConsumable[Bishop]):
    """
    Role
        - Data Holder

    Responsibilities:
        1.  Persist Blueprint and Carrier data for BishopValidator.

    Attributes:
        carrier: BishopCarrier
        blueprint: Optional[BishopBlueprint]

    Provides:

    Super Class:
        RankConsumable
    """

    def __init__(
            self,
            reference: BishopCarrier,
            blueprint: Optional[BishopBlueprint] | None = None,
    ):
        """
        Args:
            reference: BishopCarrier
            blueprint: Optional[BishopBlueprint]
        """
        super().__init__(reference=reference, blueprint=blueprint)
        
    @property
    def reference(self) -> BishopCarrier:
        return cast(BishopCarrier, super().reference)
    
    @property
    def blueprint(self) -> Optional[BishopBlueprint]:
        return cast(BishopBlueprint, super().blueprint)