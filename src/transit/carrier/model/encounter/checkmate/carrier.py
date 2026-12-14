# src/transit/carrier/model/encounter/checkmate/carrier.py

"""
Module: transit.carrier.model.encounter.checkmate.carrier
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from domain import CheckmateEncounter, CheckmateEncounterBlueprint
from transit import EncounterCarrier


class CheckmateEncounterCarrier(EncounterCarrier[CheckmateEncounter]):
    """
    Role:
        -   Boundary Carrier Interface

    Responsibilities:
        1.  Transport a hydrated CheckmateEncounter or its Blueprint.

    Attributes:
        size: int
        is_empty: bool
        is_not_consistent: bool
        has_model: bool
        has_blueprint: bool
        entity: [CheckmateEncounter | CheckmateEncounterBlueprint]

    Provides:
        -   def extract_blueprint() -> Optional[CheckmateEncounterBlueprint]

    Super Class:
        EncounterCarrier
    """
    
    def __init__(
            self,
            model: Optional[CheckmateEncounter] | None = None,
            blueprint: Optional[CheckmateEncounterBlueprint] | None = None,
    ):
        """
        Args:
            model: Optional[CheckmateEncounter]
            blueprint: Optional[CheckmateEncounterBlueprint]
        """
        super().__init__()
        self._model = model
        self._blueprint = blueprint
    
    @property
    def entity(self) -> Optional[CheckmateEncounter | CheckmateEncounterBlueprint]:
        if self.is_empty:
            return None
        if self.has_concrete_item:
            return self._model
        return self._blueprint
    
    @property
    def has_concrete_item(self) -> bool:
        return (
                self._model is not None and
                self._blueprint is None and
                isinstance(self._model, CheckmateEncounter)
        )
    
    @property
    def has_blueprint(self) -> bool:
        return (
                not self.has_concrete_item and
                isinstance(self._blueprint, CheckmateEncounterBlueprint)
        )
    
    def extract_blueprint(self) -> Optional[CheckmateEncounterBlueprint]:
        if self.is_empty: return None
        if self.has_blueprint: return self._blueprint
        
        model = cast(CheckmateEncounter, self._model)
        return CheckmateEncounterBlueprint(
            id=model.id,
            victim=model.victim,
            attacker_maneuver=model.attacker_maneuver,
        )


