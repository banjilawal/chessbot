# src/production/resource/consumable/root/model/encounter/kill/resource.py

"""
Module: production.resource.consumable.root.model.encounter.kill.resource
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from domain import (
    KillEncounter, KillEncounterBlueprint
)
from production import EncounterConsumable
from transit import KillEncounterCarrier


class KillEncounterConsumable(EncounterConsumable[KillEncounter]):
    """
    Role
        - Data Holder

    Responsibilities:
        1.  Persist Blueprint and Carrier data for KillEncounterValidator.

    Attributes:
        carrier: KillEncounterCarrier
        blueprint: Optional[KillEncounterBlueprint]

    Provides:

    Super Class:
        EncounterConsumable
    """

    def __init__(
            self,
            reference: KillEncounterCarrier,
            blueprint: Optional[KillEncounterBlueprint] | None = None,
    ):
        """
        Args:
            reference: KillEncounterCarrier
            blueprint: Optional[KillEncounterBlueprint[T]
        """
        super().__init__(reference=reference, blueprint=blueprint)
        
    @property
    def reference(self) -> KillEncounterCarrier:
        return cast(KillEncounterCarrier, super().reference)
    
    @property
    def blueprint(self) -> Optional[KillEncounterBlueprint]:
        return cast(KillEncounterBlueprint, super().blueprint)