# src/fabrication/builder/space/diagonal/northwesteast/fabrication/builder.py

"""
Module: fabrication.builder.space.diagonal.northwest.builder
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from domain.blueprint import NorthwestDiagonalBlueprint

from artifcat import BuildResult
from fabrication.builder import DiagonalBuilder
from assurance.validator import NorthwestDiagonal
from util import  LoggingLevelRouter
  
  
class NorthwestDiagonalBuilder(DiagonalBuilder[NorthwestDiagonal]):
    """
    Role
        - Builder

    Responsibilities:
        1.  Create a NorthwestDiagonal instance from the safe blueprint.

    Attributes:

    Provides:
        -   def execute(self, blueprint: NorthwestDiagonalBlueprint,) -> BuildResult[NorthwestDiagonal]

    Super Class:
        DiagonalBuilder
    """
    
    @LoggingLevelRouter.monitor
    def execute(self, blueprint: NorthwestDiagonalBlueprint,) -> BuildResult[NorthwestDiagonal]:
        """
        Assemble a Northwest from the Blueprint's contents.

        Args:
            blueprint: NorthwestDiagonalBlueprint
        Returns:
            BuildResult[NorthwestDiagonal]
        Raises:
        """
        method = f"{self.__class__.__name__}.execute"
        return BuildResult.success(NorthwestDiagonal(origin=blueprint.origin))
        
        
