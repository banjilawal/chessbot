# src/space/step/axis/function.py

"""
Module: space.step.axis.function
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Generic, TypeVar

from domain import Vector
from space import Axis,  StepFunction

T = TypeVar("T", bound="Axis")

class AxialStepFunction(StepFunction[T], ABC, Generic[T]):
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
    _delta: Vector
    
    def __init__(self, delta: Vector):
        self._delta = delta
        
    @property
    def delta(self) -> Vector:
        return self._delta
        
    
    