# src/production/resource/consumable/root/model/rank/queen/resource.py

"""
Module: production.resource.consumable.root.model.rank.queen.resource
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from domain import Queen, QueenBlueprint
from transit import QueenCarrier


class QueenConsumable(RankConsumable[Queen]):
    """
    Role
        - Data Holder

    Responsibilities:
        1.  Persist Blueprint and Carrier data for QueenValidator.

    Attributes:
        carrier: QueenCarrier
        blueprint: Optional[QueenBlueprint]

    Provides:

    Super Class:
        RankConsumable
    """

    def __init__(
            self,
            reference: QueenCarrier,
            blueprint: Optional[QueenBlueprint] | None = None,
    ):
        """
        Args:
            reference: QueenCarrier
            blueprint: Optional[QueenBlueprint]
        """
        super().__init__(reference=reference, blueprint=blueprint)
        
    @property
    def reference(self) -> QueenCarrier:
        return cast(QueenCarrier, super().reference)
    
    @property
    def blueprint(self) -> Optional[QueenBlueprint]:
        return cast(QueenBlueprint, super().blueprint)