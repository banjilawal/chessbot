# src/fabrication/builder/space/diagonal/southeast/fabrication/builder.py

"""
Module: fabrication.builder.space.diagonal.southeast.builder
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from domain.blueprint import SoutheastDiagonalBlueprint

from artifcat import BuildResult
from fabrication.builder import DiagonalBuilder
from assurance.validator import SoutheastDiagonal
from util import  LoggingLevelRouter
  
  
class SoutheastDiagonalBuilder(DiagonalBuilder[SoutheastDiagonal]):
    """
    Role
        - Builder

    Responsibilities:
        1.  Create a SoutheastDiagonal instance from the safe blueprint.

    Attributes:

    Provides:
        -   def execute(self, blueprint: SoutheastDiagonalBlueprint,) -> BuildResult[SoutheastDiagonal]

    Super Class:
        DiagonalBuilder
    """
    
    @LoggingLevelRouter.monitor
    def execute(self, blueprint: SoutheastDiagonalBlueprint,) -> BuildResult[SoutheastDiagonal]:
        """
        Assemble a Southeast from the Blueprint's contents.

        Args:
            blueprint: SoutheastDiagonalBlueprint
        Returns:
            BuildResult[SoutheastDiagonal]
        Raises:
        """
        method = f"{self.__class__.__name__}.execute"
        return BuildResult.success(SoutheastDiagonal(origin=blueprint.origin))
        
        
