# src/fabrication/builder/space/axial/west/fabrication/builder.py

"""
Module: fabrication.builder.space.axial.west.builder
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from domain.blueprint import WestAxialBlueprint

from artifcat import BuildResult
from fabrication.builder import AxialBuilder
from assurance.validator import WestAxial
from util import  LoggingLevelRouter
  
  
class WestAxialBuilder(AxialBuilder[WestAxial]):
    """
    Role
        - Builder

    Responsibilities:
        1.  Create a WestAxial instance from the safe blueprint.

    Attributes:

    Provides:
        -   def execute(self, blueprint: WestAxialBlueprint,) -> BuildResult[WestAxial]

    Super Class:
        AxialBuilder
    """
    
    @LoggingLevelRouter.monitor
    def execute(self, blueprint: WestAxialBlueprint,) -> BuildResult[WestAxial]:
        """
        Assemble a West from the Blueprint's contents.

        Args:
            blueprint: WestAxialBlueprint
        Returns:
            BuildResult[WestAxial]
        Raises:
        """
        method = f"{self.__class__.__name__}.execute"
        return BuildResult.success(WestAxial(origin=blueprint.origin))
        
        
