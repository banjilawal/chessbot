# src/production/resource/consumable/root/model/encounter/warning/resource.py

"""
Module: production.resource.consumable.root.model.encounter.warning.resource
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from domain import EncounterWarningBlueprint
from production import EncounterConsumable
from transit import EncounterWarningCarrier


class EncounterWarningConsumable(EncounterConsumable[EncounterWarning]):
    """
    Role
        - Data Holder

    Responsibilities:
        1.  Persist Blueprint and Carrier data for EncounterWarningValidator.

    Attributes:
        carrier: EncounterWarningCarrier
        blueprint: Optional[EncounterWarningBlueprint]

    Provides:

    Super Class:
        EncounterConsumable
    """

    def __init__(
            self,
            reference: EncounterWarningCarrier,
            blueprint: Optional[EncounterWarningBlueprint] | None = None,
    ):
        """
        Args:
            reference: EncounterWarningCarrier
            blueprint: Optional[EncounterWarningBlueprint]
        """
        super().__init__(reference=reference, blueprint=blueprint)
        
    @property
    def reference(self) -> EncounterWarningCarrier:
        return cast(EncounterWarningCarrier, super().reference)
    
    @property
    def blueprint(self) -> Optional[EncounterWarningBlueprint]:
        return cast(EncounterWarningBlueprint, super().blueprint)