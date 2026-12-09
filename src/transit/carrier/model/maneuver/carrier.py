# src/transit/carrier/model/maneuver/carrier.py

"""
Module: transit.carrier.model.maneuver.carrier
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from domain import Maneuver, ManeuverBlueprint
from transit import ModelCarrier


class ManeuverCarrier(ModelCarrier[Maneuver]):
    """
    Role:
        -   Boundary Carrier Interface

    Responsibilities:
        1.  Transport a hydrated Maneuver or its Blueprint.

    Attributes:
        size: int
        is_empty: bool
        is_not_consistent: bool
        has_model: bool
        has_blueprint: bool
        entity: [Maneuver|ManeuverBlueprint]

    Provides:
        -   def extract_blueprint() -> Optional[ManeuverBlueprint]

    Super Class:
        ModelCarrier
    """
    
    _model: Optional[Maneuver]
    _blueprint: Optional[ManeuverBlueprint]
    
    def __init__(
            self,
            model: Optional[Maneuver] | None = None,
            blueprint: Optional[ManeuverBlueprint] | None = None,
    ):
        """
        Args:
            model: Optional[Maneuver]
            blueprint: Optional[ManeuverBlueprint]
        """
        super().__init__()
        self._model = model
        self._blueprint = blueprint
    
    @property
    def entity(self) -> Optional[Maneuver|ManeuverBlueprint]:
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
                isinstance(self._model, Maneuver)
        )
    
    @property
    def has_blueprint(self) -> bool:
        return (
                not self.has_concrete_item and
                isinstance(self._blueprint, ManeuverBlueprint)
        )
    
    @property
    def size(self) -> int:
        return len([self._model, self._blueprint])
    
    @property
    def is_empty(self) -> bool:
        return self.size == 0
    
    @property
    def is_not_consistent(self) -> bool:
        return self.size > 1
    
    def extract_blueprint(self) -> Optional[ManeuverBlueprint]:
        if self.is_empty: return None
        if self.has_blueprint: return self._blueprint
        
        model = cast(Maneuver, self._model)
        return ManeuverBlueprint(
            traveler=model.traveler,
            path=model.path,
            benefit=model.benefit,
            attack=model.attack,
        )

