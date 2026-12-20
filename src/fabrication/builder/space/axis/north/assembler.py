# src/fabrication/builder/space/axial/north/fabrication/builder.py

"""
Module: fabrication.builder.space.axial.north.builder
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from domain.blueprint import NorthAxialBlueprint

from artifcat import BuildResult
from fabrication.builder import AxialBuilder
from space import NorthAxial
from util import  LoggingLevelRouter
  
  
class NorthAxialBuilder(AxialBuilder[NorthAxial]):
    """
    Role
        - Builder

    Responsibilities:
        1.  Create a NorthAxial instance from the safe blueprint.

    Attributes:

    Provides:
        -   def execute(self, blueprint: NorthAxialBlueprint,) -> BuildResult[NorthAxial]

    Super Class:
        AxialBuilder
    """
    
    @LoggingLevelRouter.monitor
    def execute(self, blueprint: NorthAxialBlueprint,) -> BuildResult[NorthAxial]:
        """
        Assemble a North from the Blueprint's contents.

        Args:
            blueprint: NorthAxialBlueprint
        Returns:
            BuildResult[NorthAxial]
        Raises:
        """
        method = f"{self.__class__.__name__}.execute"
        return BuildResult.success(NorthAxial(endpoint_a=blueprint.origin))
        
        
