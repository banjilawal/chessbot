# src/space/quadrant/northeast/space.py

"""
Module: space.quadrant.northeast.space
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from domain import QuadrantTerminus, Vector
from space import NortheastDiagonalStepFunction, DiagonalSpace


class NortheastDiagonal(DiagonalSpace):
    """
    Role:
        - Data Holder

    Responsibilities:
        1.  Quadrant bounded between U(x_i, y_i) <= V(num_columns - 1 , 0).

    Attributes:
        origin: Vector
        endpoint_a: Vector = QuadrantTerminus.NORTHEAST.vector,
        endpoint_b: Vector = QuadrantTerminus.SOUTHWEST.vector
        step_function: NortheastDiagonalStepFunction
        
    Provides:

    Super Class:
        Quadrant
    """
    
    def __init__(
            self,
            origin: Vector,
            step_function: Optional[NortheastDiagonalStepFunction] | None = None,
    ):
        """
        Args:
            origin: Vector,
            step_function: Optional[NortheastDiagonalStepFunction]
        """
        super().__init__(
            origin=origin,
            endpoint_a=QuadrantTerminus.NORTHEAST.vector,
            endpoint_b=QuadrantTerminus.SOUTHWEST.vector,
            step_function=step_function or NortheastDiagonalStepFunction()
        )
        
    @property
    def step_function(self) -> NortheastDiagonalStepFunction:
        return cast(NortheastDiagonalStepFunction, super().step_function)
        
    