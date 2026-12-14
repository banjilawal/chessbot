# src/space/step/northwest/function.py

"""
Module: space.step.northwest.function
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations


from space import DiagonalStepFunction, NorthwestDiagonal


class NorthwestDiagonalStepFunction(
    DiagonalStepFunction[
        NorthwestDiagonal
    ]
):
    """
    Role:
        -   LinearFunction, 2D Iteration

    Responsibilities:
        1.  Projection to the next Vector on a 2D plane.

    Attributes:
        slope: int = -1
        delta_x: int = -1
        
    Provides:

    Super Class:
        DiagonalStepFunction
    """
    
    def __init__(
            self,
            slope: int = 1,
            delta_x: int = -1,
    ):
        """
        Args:
            slope: int = -1
            delta_x: int = -1
        """
        super().__init__(slope=slope, delta_x=delta_x)
        self._slope = slope
        self._delta_x = delta_x
        
    
    