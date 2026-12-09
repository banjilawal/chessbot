# src/production/resource/root/context/encounter/checkmate/resource.py

"""
Module: production.resource.root.context.encounter.checkmate.resource
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from domain import CheckmateEncounter, CheckmateEncounterContextBlueprint, EncounterContextConsumable
from transit import CheckmateEncounterContextCarrier


class CheckmateEncounterContextConsumable(EncounterContextConsumable[CheckmateEncounterContext]):
    """
    Role
        - Data Holder

    Responsibilities:
        1.  Persist ContextBlueprint and ContextCarrier data for CheckmateEncounterValidator.

    Attributes:
        contextCarrier: CheckmateEncounterContextCarrier
        blueprint: Optional[CheckmateEncounterContextBlueprint]

    Provides:

    Super Class:
        EncounterContextConsumable
    """

    def __init__(
            self,
            reference: CheckmateEncounterContextCarrier,
            blueprint: Optional[CheckmateEncounterContextBlueprint] | None = None,
    ):
        """
        Args:
            reference: CheckmateEncounterContextCarrier
            blueprint: Optional[CheckmateEncounterContextBlueprint]
        """
        super().__init__(reference=reference, blueprint=blueprint)
        
    @property
    def reference(self) -> CheckmateEncounterContextCarrier:
        return cast(CheckmateEncounterContextCarrier, super().reference)
    
    @property
    def blueprint(self) -> Optional[CheckmateEncounterContextBlueprint]:
        return cast(CheckmateEncounterContextBlueprint, super().blueprint)