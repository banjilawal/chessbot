# src/space/diagonal/space.py

"""
Module: space.diagonal.space
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import cast

from domain import Vector
from space import DiagonalStepFunction, Space


class DiagonalSpace(Space):
    """
    Role:
        -   Definition

    Responsibilities:
        1.  A diagonal line whose root is the Space's origin.
        2.  A diagonal is bounded by two axial.

    Attributes:
        origin: Vector
        destination: Vector
        
    Provides:

    Super Class:
        Space
    """
    
    def __init__(
            self,
            origin: Vector,
            endpoint_a: Vector,
            endpoint_b: Vector,
            step_function: DiagonalStepFunction
    ):
        """
        Args:
            origin: Vector
            endpoint_a: Vector
            endpoint_b: Vector
            step_function: DiagonalStepFunction
        """
        
        super().__init__(
            origin=origin,
            endpoint_a=endpoint_a,
            endpoint_b=endpoint_b,
            step_function=step_function
        )
    
    @property
    def step_function(self) -> DiagonalStepFunction:
        return cast(DiagonalStepFunction, super().step_function)
        

        
    