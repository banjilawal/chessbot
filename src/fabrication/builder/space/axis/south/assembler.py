# src/fabrication/builder/space/axial/south/fabrication/builder.py

"""
Module: fabrication.builder.space.axial.south.builder
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from domain.blueprint import SouthAxialBlueprint

from artifcat import BuildResult
from fabrication.builder import AxialBuilder
from assurance.validator import SouthAxial
from util import  LoggingLevelRouter
  
  
class SouthAxialBuilder(AxialBuilder[SouthAxial]):
    """
    Role
        - Builder

    Responsibilities:
        1.  Create a SouthAxial instance from the safe blueprint.

    Attributes:

    Provides:
        -   def execute(self, blueprint: SouthAxialBlueprint,) -> BuildResult[SouthAxial]

    Super Class:
        AxialBuilder
    """
    
    @LoggingLevelRouter.monitor
    def execute(self, blueprint: SouthAxialBlueprint,) -> BuildResult[SouthAxial]:
        """
        Assemble a South from the Blueprint's contents.

        Args:
            blueprint: SouthAxialBlueprint
        Returns:
            BuildResult[SouthAxial]
        Raises:
        """
        method = f"{self.__class__.__name__}.execute"
        return BuildResult.success(SouthAxial(origin=blueprint.origin))
        
        
