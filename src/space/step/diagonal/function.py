# src/space/step/diagonal/function.py

"""
Module: space.step.diagonal.function
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Generic, TypeVar

from space import DiagonalSpace,  StepFunction

T = TypeVar("T", bound="DiagonalSpace")

class DiagonalStepFunction(StepFunction[T], ABC, Generic[T]):
    """
    Role:
        -   LinearFunction, 2D Iteration

    Responsibilities:
        1.  Projection to the next Vector on a 2D plane.

    Attributes:
        slope: int
        delta_x: int
        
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
        return self._delta_x
