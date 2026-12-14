# src/space/axial/space.py

"""
Module: space.axial.space
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import cast

from domain import Vector
from space import AxialStepFunction, Space, StepFunction


class AxialSpace(Space, ABC):
    """
    Role:
        -   Definition

    Responsibilities:
        1.  A horizontal or vertical line whose root is the Space's origin.

    Attributes:
        
    Provides:

    Super Class:
        Space
    """
    
    def __init__(
            self,
            origin: Vector,
            endpoint_a: Vector,
            endpoint_b: Vector,
            step_function: StepFunction
    ):
        """
        Args:
            origin: Vector
            endpoint_a: Vector
            endpoint_b: Vector
            step_function: StepFunction
        """
        
        super().__init__(
            origin=origin,
            endpoint_a=endpoint_a,
            endpoint_b=endpoint_b,
            step_function=step_function
        )
        
    @property
    def step_function(self) -> AxialStepFunction:
        return cast(AxialStepFunction, super().step_function)

        
    