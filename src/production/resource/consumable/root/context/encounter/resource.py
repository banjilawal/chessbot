# src/production/resource/root/context/encounter/resource.py

"""
Module: production.resource.root.context.encounter.resource
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations


from typing import Generic, Optional, TypeVar, cast

from production import ContextConsumable

T = TypeVar("T", bound="Encounter")

class EncounterContextConsumable(ContextConsumable[T], Generic[TContext]):
    """
    Role
        - Data Holder

    Responsibilities:
        1.  Persist ContextBlueprint and ContextCarrier data for EncounterValidator.

    Attributes:
        contextCarrier: EncounterContextCarrier
        blueprint: Optional[EncounterContextBlueprint]

    Provides:

    Super Class:
        ContextConsumable
    """

    def __init__(
            self,
            reference: EncounterContextCarrier[T],
            blueprint: Optional[EncounterContextBlueprint] | None = None,
    ):
        """
        Args:
            reference: EncounterContextCarrier[T]
            blueprint: Optional[EncounterContextBlueprint[T]]
        """
        super().__init__(reference=reference, blueprint=blueprint)
        
    @property
    def reference(self) -> EncounterContextCarrier[T]:
        return cast(EncounterContextCarrier, super().reference)
    
    @property
    def blueprint(self) -> Optional[EncounterContextBlueprint[T]]:
        return cast(EncounterContextBlueprint[T], super().blueprint)