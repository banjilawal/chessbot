# src/space/axial/horizontal/space.py

"""
Module: space.axial.horizontal.space
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from domain import AxialTerminus, Vector
from space import AxialSpace, HorizontalAxisStepFunction


class HorizontalAxis(AxialSpace):
    """
    Role:
        - Data Holder

    Responsibilities:
        1.  Axial bounded between U(x_i, y_i) <= V(num_columns - 1, y_i).

    Attributes:
        origin: Vector
        endpoint_a: Vector = Vector(x=AxialTerminus.WEST.vector.x, y=origin.y),
        endpoint_b: Vector = Vector(x=AxialTerminus.EAST.vector.x, y=origin.y)
        step_function: HorizontalAxisStepFunction
        
    Provides:

    Super Class:
        AxialSpace
    """

    def __init__(
            self,
            origin: Vector,
            step_function: Optional[HorizontalAxisStepFunction] | None = None,
    ):
        """
        Args:
            origin: Vector
            step_function: Optional[VerticalAxisStepFunction]
        """
        super().__init__(
            origin=origin,
            endpoint_a=Vector(x=AxialTerminus.WEST.vector.x, y=origin.y),
            endpoint_b=Vector(x=AxialTerminus.EAST.vector.x, y=origin.y),
            step_function=step_function or HorizontalAxisStepFunction(),
        )
        
    @property
    def step_function(self) -> HorizontalAxisStepFunction:
        return cast(HorizontalAxisStepFunction, super().step_function)
