# src/transit/carrier/model/account/machine/carrier.py

"""
Module: transit.carrier.model.account.machine.carrier
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, Type, cast

from domain import MachineAccount, MachineAccountBlueprint
from transit import AccountCarrier


class MachineAccountCarrier(AccountCarrier[MachineAccount]):
    """
    Role:
        -   Boundary Carrier Interface

    Responsibilities:
        1.  Transport a hydrated MachineAccount or its Blueprint.

    Attributes:
        has_concrete: bool
        has_blueprint: bool
        entity: [MachineAccount | MachineAccountBlueprint]

    Provides:
        -   def extract_blueprint() -> Optional[MachineAccountBlueprint]

    Super Class:
        MachineAccountCarrier
    """
    
    _concrete: Optional[MachineAccount]
    _blueprint: Optional[MachineAccountBlueprint]
    
    def __init__(
            self,
            concrete: Optional[MachineAccount] | None = None,
            blueprint: Optional[MachineAccountBlueprint] | None = None,
    ):
        """
        Args:
            concrete: Optional[MachineAccount]
            blueprint: Optional[MachineAccountBlueprint]
        """
        super().__init__(concrete=concrete, blueprint=blueprint)
        self._concrete = concrete or Type[MachineAccount]
        self._blueprint = blueprint or Type[MachineAccountBlueprint]
    
    @property
    def entity(self) -> Optional[MachineAccount | MachineAccountBlueprint]:
        if self.is_empty:
            return None
        if self.has_concrete_item:
            return self._concrete
        return self._blueprint
    
    @property
    def has_concrete_item(self) -> bool:
        return (
                self._concrete is not None and
                self._blueprint is None and
                isinstance(self._concrete, MachineAccount)
        )
    
    @property
    def has_blueprint(self) -> bool:
        return (
                self._concrete is None and
                self._blueprint is not None and
                isinstance(self._blueprint, MachineAccountBlueprint)
        )
  
    def extract_blueprint(self) -> Optional[MachineAccountBlueprint]:
        if self.is_empty: return None
        if self.has_blueprint: return self._blueprint
        
        concrete = cast(MachineAccount, self._concrete)
        return MachineAccountBlueprint(
            id=concrete.id,
            name=concrete.name,
        )
    
    



