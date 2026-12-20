# src/transit/dispatcher/attack/space/axial/dispatcher/attack.py

"""
Module: transit.dispatcher.attack.space.axial.attack
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import abstractmethod
from typing import Generic, TypeVar, cast

from domain.blueprint import AxialBlueprint
from transit.dispatcher.transaction.attack import SpaceAttackDispatcher
from artifcat import AttackResult
from operation.toolkit import AxialAttackToolkit
from util import LoggingLevelRouter

T = TypeVar("T", bound="Axial")


class AxialAttack(SpaceAttackDispatcher, Generic[T]):

    
    def __init__(self, attack_toolkit: AxialAttackToolkit[T]):
        super().__init__(attack_toolkit=attack_toolkit)
        
    @property
    def attack_toolkit(self) -> AxialAttackToolkit:
        return cast(AxialAttackToolkit[T], super().assembler)
        
    @abstractmethod
    @LoggingLevelRouter.monitor
    def execute(self, blueprint: AxialBlueprint[T]) -> AttackResult[T]:
        pass