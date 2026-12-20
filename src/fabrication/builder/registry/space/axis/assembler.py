# src/fabrication/builder/space/reservoir/axial/fabrication/builder.py

"""
Module: fabrication.builder.space.reservoir.axial.builder
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from fabrication.builder import SpaceReservoirBuilder
from domain.blueprint import AxialReservoirBlueprint
from surface.topology import AxialReservoir
from artifcat import BuildResult
from util import LoggingLevelRouter



class AxialReservoirBuilder(SpaceReservoirBuilder[AxialReservoir]):
    """
    Role
        - Builder

    Responsibilities:
        1.  Create a SpaceReservoir instance from the safe blueprint.

    Attributes:

    Provides:
        -   def execute(blueprint: [SpaceReservoirBlueprint[T]],,) -> BuildResult[T]

    Super Class:
        Builder
    """
    def __init__(self):
        super().__init__()
    
    
    @LoggingLevelRouter.monitor
    def execute(self, blueprint: AxialReservoirBlueprint,) -> BuildResult[AxialReservoir]:
        return BuildResult.success(AxialReservoir(origin=blueprint.origin))