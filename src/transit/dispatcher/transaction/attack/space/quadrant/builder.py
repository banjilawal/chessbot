# src/transit/dispatcher/attack/space/diagonal/dispatcher/attack.py

"""
Module: transit.dispatcher.attack.space.diagonal.attack
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import abstractmethod
from typing import Generic, TypeVar, cast

from domain.blueprint import Blueprint
from transit.dispatcher.transaction.attack import SpaceAttackDispatcher
from artifcat import AttackResult
from operation.toolkit import DiagonalAttackToolkit
from util import LoggingLevelRouter

T = TypeVar("T", bound="Diagonal")


class DiagonalAttack(SpaceAttackDispatcher, Generic[T]):

    
    def __init__(self, attack_toolkit: DiagonalAttackToolkit[T]):
        super().__init__(attack_toolkit=attack_toolkit)
        
    @property
    def attack_toolkit(self) -> DiagonalAttackToolkit:
        return cast(DiagonalAttackToolkit[T], super().assembler)
        
    @abstractmethod
    @LoggingLevelRouter.monitor
    def execute(self, blueprint: Blueprint[T]) -> AttackResult[T]:
        pass