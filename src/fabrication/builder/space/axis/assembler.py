# src/fabrication/builder/space/axial/fabrication/builder.py

"""
Module: fabrication.builder.space.axial.builder
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import abstractmethod
from typing import Generic, TypeVar

from fabrication.builder import SpaceBuilder
from domain.blueprint import AxialBlueprint
from artifcat import BuildResult

from util import LoggingLevelRouter


T = TypeVar("T", bound="Axial")

class AxialBuilder(SpaceBuilder, Generic[T]):
    """
    Role
        - Builder

    Responsibilities:
        1.  Create a Axial instance from the safe blueprint.

    Attributes:

    Provides:
        -   def execute(self, blueprint: AxialBlueprint,) -> BuildResult[Axial]

    Super Class:
        Builder
    """
    def __init__(self):
        super().__init__()
    
    @abstractmethod
    @LoggingLevelRouter.monitor
    def execute(self, blueprint: [AxialBlueprint[T]],) -> BuildResult[T]:
        pass