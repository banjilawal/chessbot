# src/request/transaction/computation/projection/quadrant/southwest/request.py

"""
Module: request.transaction.computation.projection.quadrant.southwest.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from domain import QuadrantStepFunction, VectorNode
from request import QuadrantProjectionRequest
from space import SouthwestQuadrant


class SouthwestQuadrantProjectionRequest(
    QuadrantProjectionRequest[SouthwestQuadrant]
):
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
        QuadrantProjectionRequest
     """
    
    def __init__(
            self,
            id: int,
            origin: VectorNode,
            x_step: int = QuadrantStepFunction.SOUTHWEST.x_step,
            slope: int = QuadrantStepFunction.SOUTHWEST.slope,
    ):
        """
        Args:
            id: int
            origin: VectorNode
            x_step: int
            slope: int
        """
        super().__init__(id=id, origin=origin, x_step=x_step, slope=slope)
    
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, SouthwestQuadrantProjectionRequest):
            return self.id == other.id
        return False