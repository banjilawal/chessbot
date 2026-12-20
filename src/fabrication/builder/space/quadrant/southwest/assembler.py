# src/fabrication/builder/space/diagonal/southwest/fabrication/builder.py

"""
Module: fabrication.builder.space.diagonal.southwest.builder
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from domain.blueprint import SouthwestDiagonalBlueprint

from artifcat import BuildResult
from fabrication.builder import DiagonalBuilder
from assurance.validator import SouthwestDiagonal
from util import  LoggingLevelRouter
  
  
class SouthwestDiagonalBuilder(DiagonalBuilder[SouthwestDiagonal]):
    """
    Role
        - Builder

    Responsibilities:
        1.  Create a SouthwestDiagonal instance from the safe blueprint.

    Attributes:

    Provides:
        -   def execute(self, blueprint: SouthwestDiagonalBlueprint,) -> BuildResult[SouthwestDiagonal]

    Super Class:
        DiagonalBuilder
    """
    
    @LoggingLevelRouter.monitor
    def execute(self, blueprint: SouthwestDiagonalBlueprint,) -> BuildResult[SouthwestDiagonal]:
        """
        Assemble a Southwest from the Blueprint's contents.

        Args:
            blueprint: SouthwestDiagonalBlueprint
        Returns:
            BuildResult[SouthwestDiagonal]
        Raises:
        """
        method = f"{self.__class__.__name__}.execute"
        return BuildResult.success(SouthwestDiagonal(origin=blueprint.origin))
        
        
