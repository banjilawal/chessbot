# src/fabrication/builder/space/axial/east/fabrication/builder.py

"""
Module: fabrication.builder.space.axial.east.builder
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from domain.blueprint import EastAxialBlueprint

from artifcat import BuildResult
from fabrication.builder import AxialBuilder
from space import EastAxial
from util import  LoggingLevelRouter
  
  
class EastAxialBuilder(AxialBuilder[EastAxial]):
    """
    Role
        - Builder

    Responsibilities:
        1.  Create a EastAxial instance from the safe blueprint.

    Attributes:

    Provides:
        -   def execute(self, blueprint: EastAxialBlueprint,) -> BuildResult[EastAxial]

    Super Class:
        AxialBuilder
    """
    
    @LoggingLevelRouter.monitor
    def execute(self, blueprint: EastAxialBlueprint,) -> BuildResult[EastAxial]:
        """
        Assemble a East from the Blueprint's contents.

        Args:
            blueprint: EastAxialBlueprint
        Returns:
            BuildResult[EastAxial]
        Raises:
        """
        method = f"{self.__class__.__name__}.execute"
        return BuildResult.success(EastAxial(origin=blueprint.origin))
        
        
