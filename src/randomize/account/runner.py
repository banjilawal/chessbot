# src/randomize/account/generator.py

"""
Module: randomize.account.generator
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

import random
from typing import Optional

from domain import Account
from randomize import HumanAccountGenerator, MachineAccountGenerator


class AccountGenerator:
    _human_generator: HumanAccountGenerator
    _machine_generator: MachineAccountGenerator
    
    def __init__(
            self,
            human_generator: Optional[HumanAccountGenerator] | None = None,
            machine_generator: Optional[MachineAccountGenerator] | None = None,
    ):
        """
        Args:
            human_generator: Optional[HumanAccountGenerator]
            machine_generator: Optional[MachineAccountGenerator]
        """
        self._human_generator = human_generator or HumanAccountGenerator()
        self._machine_generator = machine_generator or MachineAccountGenerator(
        
        )

    def execute(self) -> Account:
        """Return either a synthetic Human or Machine Account"""
        number = random.random() * 100
        if number < 70:
            return self._human_generator.execute()
        return self._machine_generator.execute()
    