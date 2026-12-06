# src/request/transaction/computation/projection/axis/west/request.py

"""
Module: request.transaction.computation.projection.axis.west.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from domain import AxisDelta, Vector, VectorNode
from request import AxisProjectionRequest
from space import WestAxis


class WestAxisProjectionRequest(AxisProjectionRequest[WestAxis]):
    """
     Role:
         -  Messaging

     Responsibilities:
         1. Provide a Computer details about a job.

     Attributes:
        id: int
        orgin: VectorNode
        delta: VVector = AxisDelta.WEST.vector
        
     Provides:

     Super Class:
        AxisProjectionRequest
     """
    
    def __init__(self, id: int, origin: VectorNode, delta: Vector = AxisDelta.WEST.vector):
        """
        Args:
            id: int
            origin: VectorNode
            delta: Vector = AxisDelta.WEST.vector
        """
        super().__init__(id=id, origin=origin, delta=delta)
    
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, WestAxisProjectionRequest):
            return self.id == other.id
        return False