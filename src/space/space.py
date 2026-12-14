# src/space/space.py

"""
Module: space.space
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC

from domain import Vector
from space import StepFunction


class Space(ABC):
    """
    Role:
        - Data Holder

    Responsibilities:
        1.  Define a 2D space bounded an endpoint_a and endpoint_b.

    Attributes:
        endpoint_a: Vector
        endpoint_b: Vector
        step_function: StepFunction
        
    Provides:

    Super Class:
    """
    _origin: Vector
    _endpoint_a: Vector
    _endpoint_b: Vector
    _step_function: StepFunction
    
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
        self._origin = origin
        self._endpoint_a = endpoint_a
        self._endpoint_b = endpoint_b
        self._step_function = step_function
        
    @property
    def origin(self) -> Vector:
        return self._origin
    
    @property
    def endpoint_a(self) -> Vector:
        return self._endpoint_a
    
    @property
    def endpoint_b(self) -> Vector:
        return self._endpoint_b
    
    @property
    def step_function(self) -> StepFunction:
        return self._step_function
    
    def __eq__(self, other):
        if other is self:
            return True
        if other is None:
            return False
        if isinstance(other, Space):
            return (
                    self._origin == other.origin and
                    self._endpoint_a == other.endpoint_a and
                    self._endpoint_b == other.endpoint_b,
            )
        return False