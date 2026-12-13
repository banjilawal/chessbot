# src/space/step/function.py

"""
Module: space.step.function
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Generic, TypeVar

from domain import Vector
from request import VectorValidationRequest
from space import Space

T = TypeVar("T", bound="Space")

class StepFunction(ABC, Generic[T]):
    """
    Role:
        -   LinearFunction, 2D Iteration

    Responsibilities:
        1.  Projection to the next Vector on a 2D plane until a terminus..

    Attributes:
        terminus: Vector

    Provides:

    Super Class:
    """
    _terminus: Vector
    
    def __init__(self, terminus: Vector):
        self._terminus = terminus
        
    @property
    def terminus(self) -> Vector:
        return self._terminus
    
    def __eq__(self, other: object) -> bool:
        if other is self:
            return  True
        if other is None:
            return False
        if isinstance(other, Vector):
            return self._terminus == other.terminus
        return False
    