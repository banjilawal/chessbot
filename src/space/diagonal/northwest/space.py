# src/space/quadrant/northwest/space.py

"""
Module: space.quadrant.northwest.space
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from domain import QuadrantTerminus, Vector
from space import NorthwestDiagonalStepFunction, DiagonalSpace


class NorthwestDiagonal(DiagonalSpace):
    """
    Role:
        - Data Holder

    Responsibilities:
        1.  Quadrant bounded between U(x_i, y_i) <= V(num_columns - 1 , 0).

    Attributes:
        origin: Vector
        endpoint_a: Vector = QuadrantTerminus.NORTHWEST.vector,
        endpoint_b: Vector = QuadrantTerminus.SOUTHEAST.vector
        step_function: NorthwestDiagonalStepFunction
        
    Provides:

    Super Class:
        Quadrant
    """
    
    def __init__(
            self,
            origin: Vector,
            step_function: Optional[NorthwestDiagonalStepFunction] | None = None,
    ):
        """
        Args:
            origin: Vector,
            step_function: Optional[NorthwestDiagonalStepFunction]
        """
        super().__init__(
            origin=origin,
            endpoint_a=QuadrantTerminus.NORTHWEST.vector,
            endpoint_b=QuadrantTerminus.SOUTHEAST.vector,
            step_function=step_function or NorthwestDiagonalStepFunction()
        )
        
    @property
    def step_function(self) -> NorthwestDiagonalStepFunction:
        return cast(NorthwestDiagonalStepFunction, super().step_function)
        
    