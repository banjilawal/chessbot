# src/space/axial/vertical/space.py

"""
Module: space.axial.vertical.space
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from domain import AxialTerminus, Vector
from space import Axial, VerticalAxialStepFunction


class VerticalAxial(Axial):
    """
    Role:
        - Data Holder

    Responsibilities:
        1.  Axial bounded between U(x_i, y_i) <= V(num_columns - 1, y_i).

    Attributes:
        origin: Vector
        endpoint_a: Vector(x=0, y=AxialTerminus.SOUTH.vector.y)
        endpoint_b: Vector(x=origin.x, y=0)
        step_function: VerticalAxialStepFunction
        
    Provides:

    Super Class:
        Axial
    """

    def __init__(
            self,
            origin: Vector,
            step_function: Optional[VerticalAxialStepFunction] | None = None,
    ):
        """
        Args:
            origin: Vector,
            step_function: Optional[VerticalAxialStepFunction]
        """
        super().__init__(
            origin=origin,
            endpoint_a=Vector(x=0, y=AxialTerminus.SOUTH.vector.y),
            endpoint_b=Vector(x=origin.x, y=0),
            step_function=step_function or VerticalAxialStepFunction(),
        )
    
    @property
    def step_function(self) -> VerticalAxialStepFunction:
        return cast(VerticalAxialStepFunction, super().step_function)