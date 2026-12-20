# src/space/step/vertical/function.py

"""
Module: space.step.vertical.function
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from domain import Vector
from space import AxialStepFunction, VerticalAxial


class VerticalAxialStepFunction(
    AxialStepFunction[
        VerticalAxial
    ]
):
    """
    Role:
        -   LinearFunction, 2D Iteration

    Responsibilities:
        1.  Projection to the next Vector on a 2D plane.

    Attributes:
        delta: Vector = Vector(1, 0)

    Provides:

    Super Class:
        AxialStepFunction
    """
    
    def __init__(
            self,
            delta: Vector = Vector(x=0, y=1),
    ):
        """
        Ags
            delta: Vector = Vector(1, 0)
        """
        super().__init__(delta=delta)
        
    
    