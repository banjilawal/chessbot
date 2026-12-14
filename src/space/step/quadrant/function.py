# src/space/step/quadrant/function.py

"""
Module: space.step.quadrant.function
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Generic, TypeVar

from domain import Vector
from space import Quadrant,  StepFunction

T = TypeVar("T", bound="Quadrant")

class DiagonalStepFunction(StepFunction[T], ABC, Generic[T]):
    """
    Role:
        -   LinearFunction, 2D Iteration

    Responsibilities:
        1.  Projection to the next Vector on a 2D plane.

    Attributes:

    Provides:

    Super Class:
        StepFunction
    """
    _slope: int
    _delta_x: int
    
    def __init__(
            self,
            slope: int,
            delta_x: int,
    ):
        """
        Args:
            slope: int
            delta_x: int
        """
        self._slope = slope
        self._delta_x = delta_x
        
    @property
    def slope(self) -> int:
        return self._slope
    
    @property
    def delta_x(self) -> int:
        return self._delta
    
    
    orientation: str,
    x_step: int,
    slope: int
):
"""
Args:
    orientation: str
    x_step: int
    slope: int
"""
obj = object.__new__(cls)
obj._orientation = orientation
obj._x_step = x_step
obj._slope = slope
return obj

NORTHWEST = ("northwest", -1, -1)
NORTHEAST = ("northeast", 1, -1)
SOUTHEAST = ("southeast", 1, 1)
SOUTHWEST = ("southwest", -1, 1)
    
    def __init__(self, delta: Vector):
        self._delta = delta
        
    @property
    def delta(self) -> Vector:
        return self._delta
        
    
    