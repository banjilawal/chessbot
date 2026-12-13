# src/request/transaction/capsule/projection/capsule.py

"""
Module: request.transaction.capsule.projection.capsule
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from domain import VectorNode
from request import ProjectionRequestCapsule

class QuadrantProjectionRequest(ProjectionRequestCapsule):
    """
     Role:
         -  Messaging

     Responsibilities:
         1. Provide a Computer details about a job.

     Attributes:
        id: int
        orgin: VectorNode
        x_step: int
        slope: int

     Provides:

     Super Class:
        ProjectionRequest
     """
    _x_step: int
    _slope: int
    
    def __init__(self, id: int, origin: VectorNode, x_step: int, slope: int):
        """
        Args:
            id: int
            origin: VectorNode
            x_step: int
            slope: int
        """
        super().__init__(id=id, origin=origin)
        self._x_step = x_step
        self._slope = slope
    
    @property
    def x_step(self) -> int:
        return self._x_step
    
    @property
    def slope(self) -> int:
        return self._slope
    
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, QuadrantProjectionRequest):
            return self.id == other.id
        return False