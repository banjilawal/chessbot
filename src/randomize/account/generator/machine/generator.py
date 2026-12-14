# src/randomize/account/generator/machine/generator.py

"""
Module: randomize.account.generator.machine.generator
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations


from typing import Optional

from domain import MachineAccount
from randomize import NameRandomizer
from util import IdFactory

class MachineAccountGenerator:
    _name_randomizer: NameRandomizer
    
    def __init__(
            self,
            name_randomizer: Optional[NameRandomizer] | None = None,
    ):
        """
        Args:
            name_randomizer: Optional[NameRandomizer]
        """
        self._name_randomizer = name_randomizer or NameRandomizer()

        
    
    def execute(self) -> MachineAccount:
        name = self._name_randomizer.execute()
        
        return MachineAccount(
            name=name,
            id=IdFactory.next_id(class_name="Account")
        )
    