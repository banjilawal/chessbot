# src/request/transaction/capsule/projection/capsule.py

"""
Module: request.transaction.capsule.projection.capsule
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Generic, TypeVar

from domain import Vector, VectorNode
from request import ProjectionRequestCapsule
from space import Axis

T = TypeVar("T", bound="Axis")

class AxisProjectionRequest(ProjectionRequestCapsule, Generic[T]):
    """
     Role:
         -  Messaging

     Responsibilities:
         1. Provide a Computer details about a job.

     Attributes:
        id: int
        orgin: VectorNode
        delta: Vector

     Provides:

     Super Class:
        ProjectionRequest
     """
    _delta: Vector
    
    def __init__(
            self,
            id: int,
            origin: VectorNode,
            delta: Vector,
    ):
        """
        Args:
            id: int
            origin: VectorNode
            delta: Vector
        """
        super().__init__(id=id, origin=origin)
        self._delta = delta
    
    @property
    def delta(self) -> Vector:
        return self._delta
    
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, AxisProjectionRequest):
            return self.id == other.id
        return False