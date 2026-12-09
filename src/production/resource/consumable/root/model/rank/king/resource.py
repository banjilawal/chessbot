# src/production/resource/consumable/root/model/rank/king/resource.py

"""
Module: production.resource.consumable.root.model.rank.king.resource
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from domain import King, KingBlueprint
from transit import KingCarrier


class KingConsumable(RankConsumable[King]):
    """
    Role
        - Data Holder

    Responsibilities:
        1.  Persist Blueprint and Carrier data for KingValidator.

    Attributes:
        carrier: KingCarrier
        blueprint: Optional[KingBlueprint]

    Provides:

    Super Class:
        RankConsumable
    """

    def __init__(
            self,
            reference: KingCarrier,
            blueprint: Optional[KingBlueprint] | None = None,
    ):
        """
        Args:
            reference: KingCarrier
            blueprint: Optional[KingBlueprint]
        """
        super().__init__(reference=reference, blueprint=blueprint)
        
    @property
    def reference(self) -> KingCarrier:
        return cast(KingCarrier, super().reference)
    
    @property
    def blueprint(self) -> Optional[KingBlueprint]:
        return cast(KingBlueprint, super().blueprint)